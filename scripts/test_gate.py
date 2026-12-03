import pathlib, tempfile, subprocess, unittest, json, os
from gate import authorize, stage

class GateTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.repo=pathlib.Path(self.tmp.name)/'repo';self.repo.mkdir()
        self.git('init','-q');self.git('config','user.name','Test');self.git('config','user.email','test@example.invalid')
        for m in ('cart','delivery'):
            self.write(f'modules/{m}/agent/scope.json',json.dumps({'module':m,'writable':[f'modules/{m}/src/index.js']}))
            self.write(f'modules/{m}/src/index.js','original')
            self.write(f'modules/{m}/tests/contract.test.cjs','trusted tests')
        self.write('AGENTS.md','trusted rules');self.write('.github/workflows/gate.yml','trusted workflow')
        self.base=self.commit();self.path='modules/cart/src/index.js'
    def tearDown(self): self.tmp.cleanup()
    def git(self,*a):return subprocess.check_output(['git','-C',str(self.repo),*a],stderr=subprocess.STDOUT).decode().strip()
    def write(self,p,s):f=self.repo/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(s)
    def commit(self):self.git('add','-A');self.git('commit','-qm','fixture');return self.git('rev-parse','HEAD')
    def check(self):return authorize(self.repo,self.base,self.commit(),'cart')
    def test_valid_stage_uses_baseline(self):
        self.write(self.path,'candidate');head=self.commit();out=pathlib.Path(self.tmp.name)/'staged';self.assertEqual(stage(self.repo,self.base,head,'cart',out),[self.path]);self.assertEqual((out/self.path).read_text(),'candidate');self.assertEqual((out/'modules/cart/tests/contract.test.cjs').read_text(),'trusted tests');self.assertFalse((out/'.git').exists())
    def test_other_module_rejected(self):
        self.write('modules/delivery/src/index.js','changed');self.assertRaisesRegex(ValueError,'Out of scope',self.check)
    def test_test_tampering_rejected(self):
        self.write(self.path,'candidate');self.write('modules/cart/tests/contract.test.cjs','fake');self.assertRaisesRegex(ValueError,'Out of scope',self.check)
    def test_contract_tampering_rejected(self):
        self.write('modules/cart/agent/scope.json','{}');self.assertRaisesRegex(ValueError,'Out of scope',self.check)
    def test_workflow_tampering_rejected(self):
        self.write('.github/workflows/gate.yml','fake');self.assertRaisesRegex(ValueError,'Out of scope',self.check)
    def test_added_file_rejected(self):
        self.write('modules/cart/src/extra.js','new');self.assertRaisesRegex(ValueError,'Out of scope',self.check)
    def test_deleted_file_rejected(self):
        (self.repo/self.path).unlink();self.assertRaisesRegex(ValueError,'regular',self.check)
    def test_symlink_rejected(self):
        (self.repo/self.path).unlink();(self.repo/self.path).symlink_to('/etc/passwd');self.assertRaisesRegex(ValueError,'regular',self.check)
    def test_executable_mode_rejected(self):
        os.chmod(self.repo/self.path,0o755);self.assertRaisesRegex(ValueError,'regular',self.check)
    def test_rename_rejected(self):
        (self.repo/self.path).rename(self.repo/'modules/cart/src/renamed.js');self.assertRaisesRegex(ValueError,'regular|Out of scope',self.check)
    def test_empty_candidate_rejected(self):
        self.assertRaisesRegex(ValueError,'Empty',authorize,self.repo,self.base,self.base,'cart')
    def test_wrong_base_rejected(self):
        self.write(self.path,'one');head=self.commit();self.git('checkout','--detach',self.base);self.write(self.path,'two');other=self.commit();self.assertRaisesRegex(ValueError,'descend',authorize,self.repo,head,other,'cart')
if __name__=='__main__':unittest.main()
