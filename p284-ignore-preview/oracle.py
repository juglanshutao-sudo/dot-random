from pathlib import Path
import tempfile,subprocess,os,json
root=Path(__file__).parent
cases=['*.log\n/root.txt','build/\n!build/keep.txt','build/*\n!build/keep.txt','*.txt\n!a1.txt','a?.txt\n!a1.txt','/src/*.js\n!src/keep.js','temp/\n!temp/\n*.tmp','foo\n!foo/','a/*\n!a/b/\n!a/b/keep.txt','*.txt\n!src/*.txt','/a/\n!a/b/keep.txt','*.log\n!src/*.log']
paths=['root.txt','src/root.txt','a1.txt','a2.txt','a12.txt','src/a2.txt','a.log','src/a.log','build/','build/keep.txt','build/x.txt','build/sub/x','src/build/x','build.txt','src/x.js','src/keep.js','temp/','temp/a.tmp','temp/a.txt','foo/','foo/x','a/b/','a/b/keep.txt','a/b/other.txt','a/x.txt','src/.hidden.log']
all=[]
for rules in cases:
 with tempfile.TemporaryDirectory(prefix='dot-ignore-oracle-') as tmp:
  p=Path(tmp);env={**os.environ,'GIT_CONFIG_GLOBAL':os.devnull,'GIT_CONFIG_SYSTEM':os.devnull,'GIT_CONFIG_NOSYSTEM':'1'};subprocess.run(['git','init','-q',str(p)],check=True,env=env)
  (p/'.gitignore').write_text(rules+'\n')
  for s in paths:
   f=p/s
   if s.endswith('/'):f.mkdir(parents=True,exist_ok=True)
   else:f.parent.mkdir(parents=True,exist_ok=True);f.touch()
  proc=subprocess.run(['git','-C',str(p),'-c','core.excludesFile='+os.devnull,'check-ignore','--no-index','-z','--stdin'],input=('\0'.join(x.rstrip('/') for x in paths)+'\0').encode(),stdout=subprocess.PIPE,check=False,env=env)
  assert proc.returncode in (0,1)
  canonical=set(proc.stdout.decode().split('\0'))-set(['']); actual={s for s in paths if s.rstrip('/') in canonical}
  js="const G=require('./model.js');const r=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(G.audit(r.rules,r.paths.join('\\n'))))"
  result=json.loads(subprocess.check_output(['node','-e',js],cwd=root,input=json.dumps({'rules':rules,'paths':paths}).encode()))
  assert {r['path'] for r in result if r['ignored']}==actual,(rules,actual,result)
  all.append({'rules':rules,'paths':paths,'gitIgnored':sorted(actual),'model':result})
(root/'evidence/git-oracle.json').write_text(json.dumps(all))
print('PASS',len(cases)*len(paths),'actual git check-ignore comparisons in isolated temporary repositories; no user repo changes')
