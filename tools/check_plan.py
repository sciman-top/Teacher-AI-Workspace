"""Advisory plan validation, not authorization or a scheduler."""
from __future__ import annotations

import argparse, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALID_STATUSES = {'pending', 'running', 'done', 'blocked', 'deferred', 'skipped'}
CONDITIONAL_PASS = {'done', 'deferred', 'skipped'}
VALID_LANES = {'A', 'B', 'C', 'D'}
VALID_RESOURCES = {'none', 'windows', 'host', 'office', 'teacher'}
REQUIRED_TEXT_FIELDS = (
    'steps', 'acceptance', 'fallback', 'deliverable', 'title', 'parallel_group',
    'launch_gate', 'stop_condition', 'validation_boundary', 'resource_notes',
)


def _ignored_paths(paths, root: Path = ROOT) -> set[str]:
    # Let Git interpret nested rules, negations, directory and file patterns.
    # Query directory spelling too: owned_paths may omit the trailing slash.
    queries = {q for p in paths if not p.lower().startswith('runs/')
               for q in (p, p.rstrip('/') + '/')}
    if not queries:
        return set()
    try:
        result = subprocess.run(
            ['git', '-C', str(root), 'check-ignore', '--no-index', '--stdin', '-z'],
            input=('\0'.join(sorted(queries)) + '\0').encode('utf-8'),
            capture_output=True, check=False, timeout=10,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ValueError('cannot check Git ignore rules') from exc
    if result.returncode not in (0, 1):
        raise ValueError('cannot check Git ignore rules: ' + result.stderr.decode('utf-8', errors='replace').strip())
    return {p.rstrip('/') for p in result.stdout.decode('utf-8').split('\0') if p}


def _validate_repo_path(path: str, task_id: str, field: str, require_dir: bool = False) -> None:
    if not isinstance(path, str) or not path.strip() or path != path.strip():
        raise ValueError(f"bad {field} for {task_id}")
    trimmed = path[:-1] if path.endswith('/') else path
    parts = trimmed.split('/')
    if (
        not trimmed
        or path.startswith('/')
        or '\\' in path
        or ':' in path
        or any(seg in ('', '.', '..') or seg.endswith(('.', ' ')) for seg in parts)
        or any(ord(ch) < 32 for ch in path)
        or any(ch in path for ch in '*?[]')
        or (require_dir and not path.endswith('/'))
    ):
        raise ValueError(f"invalid {field} path for {task_id}: {path}")


def _paths_overlap(a: str, b: str) -> bool:
    pa = a.lower().rstrip('/')
    pb = b.lower().rstrip('/')
    return pa == pb or pb.startswith(pa + '/') or pa.startswith(pb + '/')


def _ancestors(by: dict) -> dict:
    memo = {}

    def get(k: str) -> set:
        if k not in memo:
            anc = set()
            for d in by[k]['depends_on']:
                anc.add(d)
                anc |= get(d)
            memo[k] = anc
        return memo[k]

    for k in by:
        get(k)
    return memo


def validate(tasks):
    if not isinstance(tasks, list) or not tasks or not all(isinstance(t, dict) for t in tasks):
        raise ValueError('tasks must be a non-empty list of objects')
    if any(not isinstance(t.get('id'), str) or not t['id'].strip() for t in tasks):
        raise ValueError('missing task id')
    by = {t['id']: t for t in tasks}
    if len(by) != len(tasks):
        raise ValueError('duplicate task id')

    scopes = set()
    declared_paths = []
    for t in tasks:
        tid = t['id']
        ws = t.get('write_scope')
        if ws != f"runs/research/{tid}/" or ws in scopes:
            raise ValueError('invalid write scope')
        scopes.add(ws)
        deps = t.get('depends_on')
        if not isinstance(deps, list) or not set(deps) <= by.keys():
            raise ValueError('unknown dependency')
        if t.get('activation') not in {'required', 'conditional'}:
            raise ValueError('bad activation')
        if t.get('status', 'pending') not in VALID_STATUSES:
            raise ValueError(f"bad status for {tid}")
        if t.get('lane') not in VALID_LANES:
            raise ValueError(f"bad lane for {tid}")
        if t.get('resource') not in VALID_RESOURCES:
            raise ValueError(f"bad resource for {tid}")
        if not isinstance(t.get('wave'), int) or isinstance(t.get('wave'), bool) or t['wave'] < 0:
            raise ValueError(f"bad wave for {tid}")
        for k in REQUIRED_TEXT_FIELDS:
            if not isinstance(t.get(k), str) or not t[k].strip():
                raise ValueError(f'missing {k}')

        cs = t.get('code_scope', '')
        if not isinstance(cs, str):
            raise ValueError(f"bad code_scope for {tid}")
        if cs:
            _validate_repo_path(cs, tid, 'code_scope', require_dir=True)
            declared_paths.append((tid, 'code_scope', cs))

        owned = t.get('owned_paths')
        if not isinstance(owned, list) or not owned:
            raise ValueError(f"missing owned_paths for {tid}")
        for p in owned:
            _validate_repo_path(p, tid, 'owned_paths')
            declared_paths.append((tid, 'owned_paths', p))
        if ws not in owned:
            raise ValueError(f"owned_paths must include write_scope for {tid}")
        if cs and cs not in owned:
            raise ValueError(f"owned_paths must include code_scope for {tid}")

        tscope = t.get('test_scope')
        if not isinstance(tscope, list):
            raise ValueError(f"bad test_scope for {tid}")
        for p in tscope:
            _validate_repo_path(p, tid, 'test_scope')
            declared_paths.append((tid, 'test_scope', p))

        ireq = t.get('integration_requests')
        if not isinstance(ireq, list) or not all(isinstance(x, str) and x.strip() for x in ireq):
            raise ValueError(f"bad integration_requests for {tid}")

    ignored = _ignored_paths(p for _, _, p in declared_paths)
    for tid, field, path in declared_paths:
        if path.rstrip('/') in ignored:
            raise ValueError(f"{field} ignored by Git for {tid}: {path}")

    visiting, done = set(), set()

    def visit(k):
        if k in visiting:
            raise ValueError('cycle')
        if k in done:
            return
        visiting.add(k)
        for d in by[k]['depends_on']:
            if by[d]['wave'] > by[k]['wave']:
                raise ValueError(f"wave order violation: {k}(W{by[k]['wave']}) depends on {d}(W{by[d]['wave']})")
            visit(d)
        visiting.remove(k)
        done.add(k)

    for k in by:
        visit(k)

    # Parallel write-set exclusivity: tasks without an ancestor/descendant
    # relationship in the DAG may run concurrently and must not overlap in
    # code_scope, owned_paths, or test_scope (case-insensitive for Windows NTFS).
    anc = _ancestors(by)
    for i in range(len(tasks)):
        ta = tasks[i]
        id_a = ta['id']
        paths_a = list(ta['owned_paths']) + list(ta['test_scope'])
        cs_a = ta.get('code_scope', '')
        for j in range(i + 1, len(tasks)):
            tb = tasks[j]
            id_b = tb['id']
            if id_a in anc[id_b] or id_b in anc[id_a]:
                continue
            cs_b = tb.get('code_scope', '')
            if cs_a and cs_b and _paths_overlap(cs_a, cs_b):
                raise ValueError(f"parallel code_scope overlap: {id_a}({cs_a}) vs {id_b}({cs_b})")
            paths_b = list(tb['owned_paths']) + list(tb['test_scope'])
            for pa in paths_a:
                for pb in paths_b:
                    if _paths_overlap(pa, pb):
                        raise ValueError(f"parallel path overlap: {id_a}({pa}) vs {id_b}({pb})")
    return by


def _dep_satisfied(task: dict, dep_task: dict, dep_status: str) -> bool:
    if dep_status == 'blocked':
        return False
    if dep_task['activation'] == 'required':
        return dep_status == 'done'
    # A conditional downstream depending on a conditional prerequisite (e.g. M1-06c -> M0-06)
    # must only become ready when that prerequisite actually succeeded ('done'), not skipped/deferred.
    if task['activation'] == 'conditional':
        return dep_status == 'done'
    return dep_status in CONDITIONAL_PASS


def ready(tasks, status=None):
    by = validate(tasks)
    if status is None:
        status = {}
    if not isinstance(status, dict) or set(status) - by.keys() or any(v not in VALID_STATUSES for v in status.values()):
        raise ValueError('invalid status')
    # Dependency-satisfied for coordinator review, never automatic execution authorization.
    return [
        t for t in tasks
        if status.get(t['id'], 'pending') == 'pending'
        and all(_dep_satisfied(t, by[d], status.get(d, 'pending')) for d in t['depends_on'])
    ]


def _configure_utf8_stdout() -> None:
    if hasattr(sys.stdout, 'reconfigure'):
        try:
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        except (OSError, ValueError):
            pass


def main():
    _configure_utf8_stdout()
    p = argparse.ArgumentParser()
    p.add_argument('--status', type=Path)
    a = p.parse_args()
    tasks = json.loads((ROOT / 'plan/tasks.json').read_text(encoding='utf-8-sig'))
    status = json.loads(a.status.read_text(encoding='utf-8-sig')) if a.status else {}
    out = ready(tasks, status)
    print(f'Plan valid: {len(tasks)} tasks; ready for coordinator review (NOT authorization):')
    for t in out:
        cs = f" code={t['code_scope']}" if t.get('code_scope') else ''
        print(f"{t['id']} [W{t['wave']}/L{t['lane']}] {t['title']} {t['resource']} {t['activation']}{cs}")


if __name__ == '__main__':
    main()
