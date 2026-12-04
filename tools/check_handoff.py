"""Validate minimal crop handoff metadata and file integrity, NOT image semantics or access control."""
from __future__ import annotations

import argparse, hashlib, json, math, re, sys
from pathlib import Path

SHA = re.compile(r'^[0-9a-f]{64}$')
ID_RE = re.compile(r'^[A-Za-z0-9_-]+$')


def file_hash(p: Path) -> str:
    h = hashlib.sha256()
    with p.open('rb') as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()


def resolve(root: Path, name, must_exist: bool = True) -> Path:
    if (
        not isinstance(name, str)
        or not name
        or name != name.strip()
        or name.endswith('/')
        or chr(92) in name
        or ':' in name
        or any(ord(ch) < 32 for ch in name)
        or Path(name).is_absolute()
        or any(seg in ('', '.', '..') or seg != seg.strip() or seg.endswith('.') for seg in name.split('/'))
    ):
        raise ValueError('unsafe relative path')
    p = root / name
    resolved_root = root.resolve()
    resolved_p = p.resolve()
    if resolved_p == resolved_root or not resolved_p.is_relative_to(resolved_root):
        raise ValueError('outside task root')
    if resolved_p.is_dir():
        raise ValueError('path is a directory: ' + name)
    if must_exist and not resolved_p.is_file():
        raise ValueError('file missing: ' + name)
    return p


def number(x) -> bool:
    return type(x) in (int, float) and math.isfinite(x)


def verify_hash(root: Path, file, digest) -> None:
    if not isinstance(digest, str) or not SHA.fullmatch(digest):
        raise ValueError('bad hash')
    if file_hash(resolve(root, file, must_exist=True)) != digest:
        raise ValueError('hash mismatch: ' + file)


def _require_key(obj: dict, key: str):
    if key not in obj:
        raise ValueError(f'missing key: {key}')
    return obj[key]


def validate(data, root: Path, require_complete: bool = False):
    if not isinstance(data, dict):
        raise ValueError('manifest must be a JSON object')
    version = _require_key(data, 'version')
    if type(version) is not int or version != 1:
        raise ValueError('unknown version')
    source = _require_key(data, 'source')
    if not isinstance(source, dict):
        raise ValueError('bad source')
    verify_hash(root, _require_key(source, 'file'), _require_key(source, 'sha256'))

    items = _require_key(data, 'items')
    if not isinstance(items, list):
        raise ValueError('bad items')
    seen = set()
    pending = []
    for i in items:
        if not isinstance(i, dict):
            raise ValueError('bad item')
        k = _require_key(i, 'id')
        if not isinstance(k, str) or not ID_RE.fullmatch(k) or k in seen:
            raise ValueError('invalid/duplicate id')
        seen.add(k)
        page = _require_key(i, 'page')
        if type(page) is not int or page < 1:
            raise ValueError('bad page')
        rotation = _require_key(i, 'rotation')
        if type(rotation) is not int or rotation not in (0, 90, 180, 270):
            raise ValueError('bad rotation')
        if _require_key(i, 'coordinate_space') != 'rendered_page_top_left_points':
            raise ValueError('unsupported coordinate space')
        size = _require_key(i, 'page_size')
        rect = _require_key(i, 'rect')
        status = _require_key(i, 'status')
        if not isinstance(size, list) or len(size) != 2 or not all(number(x) and x > 0 for x in size):
            raise ValueError('bad page size')
        if status not in ('candidate', 'confirmed', 'needs_human'):
            raise ValueError('bad status')
        if rect is not None:
            if not isinstance(rect, list) or len(rect) != 4 or not all(number(x) for x in rect):
                raise ValueError('bad rectangle')
            x, y, X, Y = rect
            if not (0 <= x < X <= size[0] and 0 <= y < Y <= size[1]):
                raise ValueError('rectangle out of page')
        elif status != 'needs_human':
            raise ValueError('missing rectangle')
        if status == 'confirmed':
            verify_hash(root, _require_key(i, 'file'), _require_key(i, 'sha256'))
        else:
            file_val = i.get('file')
            sha_val = i.get('sha256')
            if sha_val is not None and file_val is None:
                raise ValueError('sha256 requires file')
            resolved_file = None
            if file_val is not None:
                resolved_file = resolve(root, file_val, must_exist=False)
            if sha_val is not None:
                if not isinstance(sha_val, str) or not SHA.fullmatch(sha_val):
                    raise ValueError('bad hash')
                if resolved_file is not None and resolved_file.is_file() and file_hash(resolved_file) != sha_val:
                    raise ValueError('hash mismatch: ' + file_val)
            pending.append(k)
    if not seen:
        raise ValueError('empty items')
    if require_complete and pending:
        raise ValueError('unconfirmed items: ' + ', '.join(pending))
    return pending


def _configure_utf8_stdout() -> None:
    if hasattr(sys.stdout, 'reconfigure'):
        try:
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        except (OSError, ValueError):
            pass


def main():
    _configure_utf8_stdout()
    p = argparse.ArgumentParser()
    p.add_argument('manifest', type=Path)
    p.add_argument('--require-complete', action='store_true')
    a = p.parse_args()
    data = json.loads(a.manifest.read_text(encoding='utf-8-sig'))
    pending = validate(data, a.manifest.parent, a.require_complete)
    print('Metadata/file checks passed only; pending:', pending)


if __name__ == '__main__':
    main()
