"""Restore one or more After Hours collections, with optional offline sources. Python 3.12+."""
from pathlib import Path, PurePosixPath
from urllib.request import Request, urlopen
from urllib.parse import quote
from collections import defaultdict
from contextlib import contextmanager
import argparse
import fnmatch
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
import zipfile

BASE = Path(__file__).resolve().parent.parent
REPO = 'ToTopAI/totop-kings-table-after-hours'
BUFFER = 1024 * 1024
TAGS = {'v1.0.0', 'masters-v1.0.0', 'project-v1.0.0', 'frames-v1.0.0'}


def destination(name):
    parts = PurePosixPath(name).parts
    if (not parts or '\\' in name or ':' in name or name.startswith('/') or
            any(part in ('', '.', '..', '.git') or part.endswith((' ', '.')) or
                part.startswith('.') and part not in ('.gitkeep', '._sc_') for part in parts)):
        raise ValueError(f'Unsafe filename {name}')
    if parts[0] not in ('AfterHours-20261217', 'Kings-Table-12-Ideas-20261217.html',
                        'Kings-Table-18-Ideas-20261217.html'):
        raise ValueError(f'Unexpected destination {name}')
    path = BASE
    for part in parts:
        path = path / part
        if path.is_symlink() or path.is_junction():
            raise ValueError(f'Unexpected linked path {path}')
    if not path.resolve().is_relative_to(BASE):
        raise ValueError(f'Outside the project {name}')
    return path


def hash_file(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def matches(path, size, digest):
    if not path.exists():
        return False
    if not path.is_file() or path.stat().st_size != size or hash_file(path) != digest:
        raise FileExistsError(f'File differs. Back it up before continuing\n{path}')
    return True


def copy_checked(stream, out, size, expected, combined=None):
    check, count = hashlib.sha256(), 0
    while data := stream.read(BUFFER):
        count += len(data)
        if count > size:
            raise ValueError('Input is larger than listed')
        check.update(data)
        if combined is not None:
            combined.update(data)
        out.write(data)
    if count != size or check.hexdigest() != expected:
        raise ValueError('Size or SHA-256 mismatch')


@contextmanager
def new_file(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, suffix='.partial', delete_on_close=False) as temp:
        yield temp
        temp.close()
        if path.exists() or path.is_symlink():
            raise FileExistsError(path)
        try:
            os.link(temp.name, path)
        except (NotImplementedError, OSError):
            with open(temp.name, 'rb') as src, path.open('xb') as out:
                shutil.copyfileobj(src, out, BUFFER)


def materialize(original, path, use_links):
    if original == path:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    if use_links:
        try:
            os.link(original, path)
            return
        except (NotImplementedError, OSError):
            pass
    with original.open('rb') as src, new_file(path) as out:
        shutil.copyfileobj(src, out, BUFFER)


@contextmanager
def attachment(item, offline):
    name, size, digest = item['name'], item['bytes'], item['sha256']
    if offline is not None:
        path = offline / name
        if not matches(path, size, digest):
            raise FileNotFoundError(path)
        yield path
        return
    url = f"https://github.com/{REPO}/releases/download/{item['tag']}/{quote(name)}"
    with tempfile.NamedTemporaryFile(dir=BASE, suffix='.part', delete_on_close=False) as temp:
        for attempt in range(4):
            try:
                temp.seek(0)
                temp.truncate(0)
                print('Downloading', name, flush=True)
                req = Request(url, headers={'User-Agent': 'AfterHoursArchive/1.0'})
                with urlopen(req, timeout=240) as stream:
                    copy_checked(stream, temp, size, digest)
                temp.close()
                break
            except (ConnectionError, TimeoutError, OSError, ValueError):
                if attempt == 3:
                    raise
                time.sleep(2 ** (attempt + 1))
        yield Path(temp.name)


def read_index():
    data = json.loads((BASE / 'archive/index.json').read_text(encoding='utf8'))
    if data['v'] != 1 or data['repo'] != REPO:
        raise ValueError('Wrong project index')
    files, assets, git = data['files'], data['assets'], data['git']
    seen = set()
    for p, (n, h, group) in files.items():
        if (p.casefold() in seen or n < 0 or not re.fullmatch('[0-9a-f]{64}', h)
                or group not in data['sets']):
            raise ValueError(f'Invalid inventory entry {p}')
        seen.add(p.casefold())
    names, sources = set(), defaultdict(list)
    for item in assets:
        name, tag, mode = item['name'], item['tag'], item['mode']
        if (tag not in TAGS or name in names or '..' in name or
                not re.fullmatch('[A-Za-z0-9][A-Za-z0-9.-]{1,190}', name) or
                mode not in ('file', 'zip', 'part') or item['bytes'] < 0 or
                not re.fullmatch('[0-9a-f]{64}', item['sha256'])):
            raise ValueError(f'Invalid release entry {name}')
        names.add(name)
        for p in (item['paths'] if mode == 'zip' else [item['path']]):
            sources[files[p][1]].append((item, p))
    git_paths = {h: p for p, h in git.items()}
    for _, (size, h, _) in files.items():
        if h not in sources and h not in git_paths:
            raise ValueError('Missing source for a file in the index')
    return data, sources, git_paths


def run(args):
    index, sources, git_paths = read_index()
    files = index['files']
    choice = set(index['sets']) if args.set == 'all' else set(args.set.split(','))
    if not choice.issubset(index['sets']):
        raise ValueError('Available sets: ' + ', '.join(index['sets']))
    selected = defaultdict(list)
    for p, (size, h, group) in files.items():
        if group in choice and (not args.match or fnmatch.fnmatchcase(p, args.match)):
            selected[h].append(p)
    if not selected:
        raise ValueError('No matching files')
    print(sum(map(len, selected.values())), 'files selected.')
    if args.list:
        names = {item['name'] for h in selected for item, _ in sources.get(h, [])}
        for a in index['assets']:
            if a['name'] in names:
                print(a['tag'], a['name'], round(a['bytes']/2**20, 2), 'MiB')
        return

    found = {}
    missing = defaultdict(list)
    for digest, pp in selected.items():
        for p in pp:
            dest = destination(p)
            if matches(dest, files[p][0], digest):
                found[digest] = dest
            else:
                missing[digest].append(p)
    count = sum(map(len, missing.values()))
    print(count, 'files missing.', flush=True)
    if args.check:
        if count:
            for paths in list(missing.values())[:12]:
                print('Missing', paths[0])
            return 1
        return 0
    offline = args.from_dir.resolve(strict=True) if args.from_dir else None
    zips = defaultdict(list)
    for h, paths in missing.items():
        dst = destination(paths[0])
        size = files[paths[0]][0]
        if h in found:
            continue
        if h in git_paths:
            local = destination(git_paths[h])
            if not matches(local, size, h):
                raise FileNotFoundError(f'Restore this tracked file from the repository: {local}')
            found[h] = local
            continue
        records = sources[h]
        item, member = records[0]
        if item['mode'] == 'zip':
            zips[item['name']].append((h, member, dst))
            continue
        if item['mode'] == 'file':
            with attachment(item, offline) as src, src.open('rb') as stream, new_file(dst) as out:
                copy_checked(stream, out, size, h)
        else:
            whole = hashlib.sha256()
            with new_file(dst) as out:
                for part, _ in sorted(records, key=lambda row: row[0]['offset']):
                    if part['offset'] != out.tell():
                        raise ValueError(f'Bad part order for {dst}')
                    with attachment(part, offline) as src, src.open('rb') as stream:
                        copy_checked(stream, out, part['bytes'], part['sha256'], whole)
                if whole.hexdigest() != h or out.tell() != size:
                    raise ValueError(f'Incomplete file {dst}')
        found[h] = dst
    lookup = {a['name']: a for a in index['assets']}
    for name, jobs in zips.items():
        item = lookup[name]
        with attachment(item, offline) as src, zipfile.ZipFile(src) as z:
            if z.namelist() != item['paths']:
                raise ValueError(f'Archive contents differ from the index: {name}')
            for h, path, dst in jobs:
                with z.open(path) as stream, new_file(dst) as out:
                    copy_checked(stream, out, files[path][0], h)
                found[h] = dst
    for h, paths in missing.items():
        for name in paths:
            materialize(found[h], destination(name), args.link_duplicates)
    print('Restored', count, 'files.')
    return 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--set', default='screen', help='screen, all, or comma-separated set names')
    parser.add_argument('--match', help='only matching project paths, e.g. "*19-The-Last-Turn*"')
    parser.add_argument('--link-duplicates', action='store_true', help='use hardlinks for identical files')
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument('--from-dir', type=Path, help='offline folder of already downloaded attachments')
    flags.add_argument('--check', action='store_true', help='verify without downloading')
    flags.add_argument('--list', action='store_true', help='print release attachment names without downloading')
    sys.exit(run(parser.parse_args()))
