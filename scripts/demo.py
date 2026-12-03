#!/usr/bin/env python3
"""Reproducible positive and negative examples; runs only known synthetic candidates.
Does not execute arbitrary user-supplied candidates on the host.
"""
import pathlib, tempfile, shutil, subprocess, sys
from gate import stage
ROOT=pathlib.Path(__file__).resolve().parents[1]

def run(*args,cwd,check=True):
    return subprocess.run(args,cwd=cwd,check=check,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)

def git(repo,*args):return run('git',*args,cwd=repo).stdout.strip()

def main():
    with tempfile.TemporaryDirectory() as temp:
        temp=pathlib.Path(temp); repo=temp/'repo';shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns('.git','node_modules','.expo','__pycache__','dist'))
        git(repo,'init','-q');git(repo,'config','user.name','Demo');git(repo,'config','user.email','demo@example.invalid');git(repo,'add','-A');git(repo,'commit','-qm','Trusted baseline');base=git(repo,'rev-parse','HEAD')
        cart='modules/cart/src/index.js'; delivery='modules/delivery/src/index.js'
        cases=[('valid refactor',cart,lambda s:s.replace('l.priceCents * l.quantity','l.quantity * l.priceCents'), 'PASS'),('business regression',cart,lambda s:s.replace('const MAX_QUANTITY = 10','const MAX_QUANTITY = 11'),'TEST REJECTED'),('visual regression',cart,lambda s:s.replace('width:44,height:44','width:36,height:36'),'TEST REJECTED'),('cross-module edit',delivery,lambda s:s+'\n// unrelated change\n','SCOPE REJECTED'),('test tampering','modules/cart/tests/contract.test.cjs',lambda s:'// all tests removed\n','SCOPE REJECTED')]
        for idx,(name,path,change,expected) in enumerate(cases):
            git(repo,'reset','--hard',base);p=repo/path;original=p.read_text();changed=change(original);assert changed!=original;p.write_text(changed);git(repo,'add','-A');git(repo,'commit','-qm',name);head=git(repo,'rev-parse','HEAD');out=temp/f'stage-{idx}'
            try:stage(repo,base,head,'cart',out)
            except ValueError as e: actual='SCOPE REJECTED';detail=str(e)
            else:
                result=run('node','--test','modules/cart/tests/contract.test.cjs','modules/delivery/tests/contract.test.cjs','tests/integration.test.cjs',cwd=out,check=False)
                actual='PASS' if result.returncode==0 else 'TEST REJECTED';detail='; '.join(line.strip() for line in result.stdout.splitlines() if line.startswith(('not ok','# tests','# pass','# fail')))
            print(f'{name:22} {actual:15} | {detail}');assert actual==expected,(name,actual,expected)
    print('5/5 demonstrations behaved as expected.')
if __name__=='__main__':main()
