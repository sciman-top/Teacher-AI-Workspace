"""Advisory plan validation, not authorization or a scheduler."""
import argparse, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALID_STATUSES = {'pending', 'running', 'done', 'blocked', 'deferred', 'skipped'}
CONDITIONAL_PASS = {'done', 'deferred', 'skipped'}
VALID_LANES = {'A', 'B', 'C', 'D'}
VALID_RESOURCES = {'none', 'windows', 'host', 'office', 'teacher'}


def _scopes_overlap(a: str, b: str) -> bool:
    return a == b or a.startswith(b) or b.startswith(a)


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
    by = {t['id']: t for t in tasks}
    if len(by) != len(tasks):
        raise ValueError('duplicate task id')
    scopes = set()
    for t in tasks:
        if t['write_scope'] != f"runs/research/{t['id']}/" or t['write_scope'] in scopes:
            raise ValueError('invalid write scope')
        scopes.add(t['write_scope'])
        if not set(t['depends_on']) <= by.keys():
            raise ValueError('unknown dependency')
        if t['activation'] not in {'required', 'conditional'}:
            raise ValueError('bad activation')
        if t.get('lane') not in VALID_LANES:
            raise ValueError(f"bad lane for {t['id']}")
        if t.get('resource') not in VALID_RESOURCES:
            raise ValueError(f"bad resource for {t['id']}")
        if not isinstance(t.get('wave'), int) or isinstance(t.get('wave'), bool) or t['wave'] < 0:
            raise ValueError(f"bad wave for {t['id']}")
        for k in ('steps', 'acceptance', 'fallback', 'deliverable', 'title', 'parallel_group'):
            if not str(t.get(k, '')).strip():
                raise ValueError(f'missing {k}')
        cs = t.get('code_scope', '')
        if not isinstance(cs, str):
            raise ValueError(f"bad code_scope for {t['id']}")
        if cs:
            if cs.startswith('/') or '\\' in cs or '..' in cs.split('/') or not cs.endswith('/'):
                raise ValueError(f"invalid code_scope path for {t['id']}: {cs}")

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

    # Parallel code_scope exclusivity: any two tasks without an ancestor/descendant
    # relationship in the DAG may run concurrently and must not overlap in code_scope.
    anc = _ancestors(by)
    scoped = [(t['id'], t.get('code_scope', '')) for t in tasks if t.get('code_scope', '')]
    for i in range(len(scoped)):
        id_a, scope_a = scoped[i]
        for j in range(i + 1, len(scoped)):
            id_b, scope_b = scoped[j]
            if id_a not in anc[id_b] and id_b not in anc[id_a]:
                if _scopes_overlap(scope_a, scope_b):
                    raise ValueError(f"parallel code_scope overlap: {id_a}({scope_a}) vs {id_b}({scope_b})")
    return by


def _dep_satisfied(dep_task: dict, dep_status: str) -> bool:
    if dep_status == 'blocked':
        return False
    if dep_task['activation'] == 'required':
        return dep_status == 'done'
    return dep_status in CONDITIONAL_PASS


def ready(tasks, status=None):
    by = validate(tasks)
    status = status or {}
    if set(status) - by.keys() or any(v not in VALID_STATUSES for v in status.values()):
        raise ValueError('invalid status')
    # Dependency-satisfied for coordinator review, never automatic execution authorization.
    return [
        t for t in tasks
        if status.get(t['id'], 'pending') == 'pending'
        and all(_dep_satisfied(by[d], status.get(d, 'pending')) for d in t['depends_on'])
    ]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--status', type=Path)
    a = p.parse_args()
    tasks = json.loads((ROOT / 'plan/tasks.json').read_text(encoding='utf-8'))
    status = json.loads(a.status.read_text(encoding='utf-8')) if a.status else {}
    out = ready(tasks, status)
    print(f'Plan valid: {len(tasks)} tasks; ready for coordinator review (NOT authorization):')
    for t in out:
        cs = f" code={t['code_scope']}" if t.get('code_scope') else ''
        print(f"{t['id']} [W{t['wave']}/L{t['lane']}] {t['title']} {t['resource']} {t['activation']}{cs}")


if __name__ == '__main__':
    main()
