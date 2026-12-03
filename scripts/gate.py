#!/usr/bin/env python3
"""Trusted gate: inspect commits as data; materialize only authorized regular files.
Run this script from a maintainer-controlled baseline, never from the candidate.
"""
import argparse, json, os, pathlib, subprocess, sys

MODULES = ('cart', 'delivery')

def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])

def resolve(repo, ref):
    return git(repo, 'rev-parse', '--verify', '--end-of-options', ref+'^{commit}').decode().strip()

def authorize(repo, base, head, module):
    if module not in MODULES:
        raise ValueError('Unknown module')
    base, head = resolve(repo, base), resolve(repo, head)
    manifest = json.loads(git(repo, 'show', f'{base}:modules/{module}/agent/scope.json'))
    expected = {f'modules/{module}/src/index.js'}
    if manifest.get('module') != module or set(manifest['writable']) != expected:
        raise ValueError('Invalid trusted scope manifest')
    if subprocess.run(['git','-C',str(repo),'merge-base','--is-ancestor',base,head]).returncode:
        raise ValueError('Candidate must descend from baseline; rebase first')
    # --no-renames reports both sides; -z handles arbitrary path bytes safely.
    changes = git(repo, 'diff', '--no-ext-diff', '--no-renames', '--name-only', '-z', base, head)
    paths = [p.decode('utf-8', errors='strict') for p in changes.split(b'\0') if p]
    if not paths:
        raise ValueError('Empty candidate')
    for path in paths:
        if path not in expected:
            raise ValueError(f'Out of scope: {path!r}')
        for ref in (base,head):
            entry = git(repo,'ls-tree','-z',ref,'--',path).split(b'\0')[0]
            if not entry.startswith(b'100644 blob '):
                raise ValueError(f'Expected regular non-executable file: {path!r}')
        data = git(repo, 'show', f'{head}:{path}')
        if len(data) > 100_000 or b'\x00' in data:
            raise ValueError('Invalid candidate source')
        data.decode('utf-8',errors='strict')
    return base,head,paths

def stage(repo, base, head, module, output):
    base,head,paths = authorize(repo,base,head,module)
    output=pathlib.Path(output)
    # Only a new empty directory, supplied by the trusted caller.
    output.mkdir(parents=True,exist_ok=False)
    # Extract known baseline paths, rejecting symlinks and unexpected modes.
    entries=git(repo,'ls-tree','-r','-z',base).split(b'\0')
    for entry in filter(None,entries):
        meta,raw=entry.split(b'\t',1); mode,kind,sha=meta.split(b' ')
        path=raw.decode('utf-8'); parts=pathlib.PurePosixPath(path).parts
        if mode not in (b'100644',b'100755') or kind!=b'blob' or any(p in ('..','.git') for p in parts) or path.startswith('/'):
            raise ValueError(f'Unsafe baseline path: {path!r}')
        target=output/path;target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(git(repo,'cat-file','blob',sha.decode()))
    for path in paths:
        (output/path).write_bytes(git(repo,'show',f'{head}:{path}'))
    return paths

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',default='.');p.add_argument('--base',required=True);p.add_argument('--head',required=True);p.add_argument('--module',required=True,choices=MODULES);p.add_argument('--stage',required=True)
    a=p.parse_args()
    try:
        paths=stage(a.repo,a.base,a.head,a.module,a.stage)
        print('SCOPE ACCEPTED: '+', '.join(paths));print('Staged trusted baseline + authorized candidate files. Run independent tests next.')
    except (ValueError, OSError, subprocess.CalledProcessError, KeyError) as e:
        print(f'SCOPE REJECTED: {e}',file=sys.stderr);return 1
    return 0
if __name__=='__main__':sys.exit(main())
