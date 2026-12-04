"""Generate or verify plan/TASKS.md from the single machine source plan/tasks.json."""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASKS_JSON = ROOT / 'plan/tasks.json'
TASKS_MD = ROOT / 'plan/TASKS.md'


def _configure_utf8_stdout() -> None:
    if hasattr(sys.stdout, 'reconfigure'):
        try:
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        except (OSError, ValueError):
            pass


def render_tasks_markdown(tasks: list[dict]) -> str:
    by_wave: dict[int, list[dict]] = defaultdict(list)
    for task in tasks:
        by_wave[int(task['wave'])].append(task)

    lines: list[str] = [
        f'# 实施任务清单（由 plan/tasks.json 自动生成，共 {len(tasks)} 项）',
        '',
        '> 本文件由 `python tools/render_tasks_md.py` 从唯一机器真源 `plan/tasks.json` 自动生成，请勿手工修改。校验漂移运行 `python tools/render_tasks_md.py --check`。',
        '',
        '全部产品任务仍为 `pending`；当前授权边界与停止点见 `START_HERE.md` 与 `DECISIONS.md`（D20及后续裁决）。Wave 为里程碑分组，实际就绪以 `depends_on`、`python tools/check_plan.py --status <状态文件>` 及协调者人工核对 `launch_gate` 为准。',
        '',
        '四泳道：A 提取与公式；B 内核/选题/题库；C 排版/预览/分发；D 成绩/Skill/验收。`code_scope` 仅作单目录兼容摘要，完整写集与接入要求见 `plan/tasks.json` 的 `owned_paths`/`test_scope`/`integration_requests`；资源摘要不替代逐操作排队。',
        '',
    ]

    for wave in sorted(by_wave):
        lines.extend([
            f'## Wave {wave}',
            '',
            '| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |',
            '|---|---|---|---|---|---|---|',
        ])
        for t in by_wave[wave]:
            deps = ', '.join(t['depends_on']) if t['depends_on'] else '—'
            cs = t['code_scope'] if t.get('code_scope') else '—'
            lines.append(
                f"| {t['id']} | {t['lane']} | {t['title']} | {deps} | {t['resource']} | {t['activation']} | {cs} |"
            )
        lines.append('')

    lines.extend([
        '## 派发与交付约定',
        '',
        '- 每张任务卡须同时读取 `plan/tasks.json` 的 `steps`、`acceptance`、`fallback`、`launch_gate`、`stop_condition` 及完整写集，报告沿用 `templates/task-report.md`。',
        '- `M1-14a` 为阶段 1A（已选解析卷直入快轨）先行实战验收门禁，不等待 `M1-11`/`M1-12`/`M1-13`/`M1-06c`；`M1-14` 承接阶段 1B 完整验收与三路对照。',
        '- `M3`（学生历史与成绩分析）为独立可选私密模块，`M4-02` 核心教学套件分发包不再被 `M3-04` 阻塞。',
        '- `M1-06c` 为条件接入，必须 `M0-06=done` 且路线采纳才启动；跳过或未验收前入口明确不支持 PDF。',
        '- 校验器 `tools/check_plan.py` 静态校验 DAG、`owned_paths`/`test_scope` 互斥、路径安全与 Git 忽略冲突；实际 worktree 隔离、运行时资源锁与执行授权仍由协调者把关。',
        '',
    ])
    return '\n'.join(lines)


def main() -> int:
    _configure_utf8_stdout()
    parser = argparse.ArgumentParser(description='Render or check plan/TASKS.md from plan/tasks.json.')
    parser.add_argument('--check', action='store_true', help='Exit non-zero if plan/TASKS.md is out of sync.')
    parser.add_argument('--tasks-json', type=Path, default=TASKS_JSON)
    parser.add_argument('--output', type=Path, default=TASKS_MD)
    args = parser.parse_args()

    tasks = json.loads(args.tasks_json.read_text(encoding='utf-8-sig'))
    expected = render_tasks_markdown(tasks)

    if args.check:
        if not args.output.exists():
            print(f'ERROR: missing generated file {args.output}', file=sys.stderr)
            return 1
        actual = args.output.read_text(encoding='utf-8-sig').replace('\r\n', '\n')
        if actual != expected:
            print(
                f'ERROR: {args.output} is out of sync with {args.tasks_json}. '
                'Run: python tools/render_tasks_md.py',
                file=sys.stderr,
            )
            return 1
        print(f'OK: {args.output} is synced with {args.tasks_json} ({len(tasks)} tasks).')
        return 0

    # Path.write_text(newline=...) was added in Python 3.10; keep 3.9 support.
    with args.output.open('w', encoding='utf-8', newline='\n') as output:
        output.write(expected)
    print(f'Rendered {args.output} ({len(tasks)} tasks).')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
