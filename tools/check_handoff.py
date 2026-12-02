"""Validate minimal crop handoff metadata and file integrity, NOT image semantics or access control."""
import argparse, hashlib, json, math, re
from pathlib import Path
SHA=re.compile(r'^[0-9a-f]{64}$')

def file_hash(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def resolve(root,name):
    if not isinstance(name,str) or not name or chr(92) in name or ':' in name or Path(name).is_absolute() or '..' in Path(name).parts: raise ValueError('unsafe relative path')
    p=root/name
    if not p.resolve().is_relative_to(root.resolve()): raise ValueError('outside task root')
    if not p.is_file(): raise ValueError('file missing: '+name)
    return p

def number(x): return type(x) in (int,float) and math.isfinite(x)
def verify_hash(root,file,digest):
    if not isinstance(digest,str) or not SHA.fullmatch(digest): raise ValueError('bad hash')
    if file_hash(resolve(root,file))!=digest: raise ValueError('hash mismatch: '+file)
def validate(data,root,require_complete=False):
    if type(data['version']) is not int or data['version']!=1: raise ValueError('unknown version')
    verify_hash(root,data['source']['file'],data['source']['sha256'])
    seen=set(); pending=[]
    for i in data['items']:
        k=i['id']
        if not isinstance(k,str) or not re.fullmatch(r'[A-Za-z0-9_-]+',k) or k in seen: raise ValueError('invalid/duplicate id')
        seen.add(k)
        if type(i['page']) is not int or i['page']<1: raise ValueError('bad page')
        if type(i['rotation']) is not int or i['rotation'] not in (0,90,180,270) or i['coordinate_space']!='rendered_page_top_left_points': raise ValueError('unsupported coordinate space')
        size=i['page_size'];rect=i['rect']; status=i['status']
        if not isinstance(size,list) or len(size)!=2 or not all(number(x) and x>0 for x in size): raise ValueError('bad page size')
        if status not in ('candidate','confirmed','needs_human'): raise ValueError('bad status')
        if rect is not None:
            if not isinstance(rect,list) or len(rect)!=4 or not all(number(x) for x in rect): raise ValueError('bad rectangle')
            x,y,X,Y=rect
            if not (0<=x<X<=size[0] and 0<=y<Y<=size[1]): raise ValueError('rectangle out of page')
        elif status!='needs_human': raise ValueError('missing rectangle')
        if status=='confirmed':
            verify_hash(root,i['file'],i['sha256'])
        else: pending.append(k)
    if not seen: raise ValueError('empty items')
    if require_complete and pending: raise ValueError('unconfirmed items: '+', '.join(pending))
    return pending

def main():
    p=argparse.ArgumentParser();p.add_argument('manifest',type=Path);p.add_argument('--require-complete',action='store_true');a=p.parse_args()
    data=json.loads(a.manifest.read_text(encoding='utf-8'))
    pending=validate(data,a.manifest.parent,a.require_complete)
    print('Metadata/file checks passed only; pending:',pending)
if __name__=='__main__': main()
