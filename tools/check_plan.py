"""Advisory plan validation, not authorization or a scheduler."""
import argparse, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
TERMINAL={'done','blocked','deferred','skipped'}

def validate(tasks):
    by={t['id']:t for t in tasks}
    if len(by)!=len(tasks): raise ValueError('duplicate task id')
    scopes=set()
    for t in tasks:
        if t['write_scope'] != f"runs/research/{t['id']}/" or t['write_scope'] in scopes: raise ValueError('invalid write scope')
        scopes.add(t['write_scope'])
        if not set(t['depends_on']) <= by.keys(): raise ValueError('unknown dependency')
        if t['activation'] not in {'required','conditional'}: raise ValueError('bad activation')
        for k in ('steps','acceptance','fallback','deliverable','title'):
            if not t[k].strip(): raise ValueError(f'missing {k}')
    visiting=set(); done=set()
    def visit(k):
        if k in visiting: raise ValueError('cycle')
        if k in done: return
        visiting.add(k)
        for d in by[k]['depends_on']: visit(d)
        visiting.remove(k); done.add(k)
    for k in by: visit(k)
    return by

def ready(tasks,status=None):
    by=validate(tasks); status=status or {}
    if set(status)-by.keys() or any(v not in TERMINAL|{'pending','running'} for v in status.values()): raise ValueError('invalid status')
    # research-complete, not necessarily successful: coordinator must review evidence
    return [t for t in tasks if status.get(t['id'],'pending')=='pending' and all(status.get(d) in TERMINAL for d in t['depends_on'])]

def main():
    p=argparse.ArgumentParser();p.add_argument('--status',type=Path);a=p.parse_args()
    tasks=json.loads((ROOT/'plan/tasks.json').read_text(encoding='utf-8'))
    status=json.loads(a.status.read_text(encoding='utf-8')) if a.status else {}
    out=ready(tasks,status)
    print(f'Plan valid: {len(tasks)} tasks; ready for coordinator review (NOT authorization):')
    for t in out: print(t['id'],t['title'],t['resource'],t['activation'])
if __name__=='__main__': main()
