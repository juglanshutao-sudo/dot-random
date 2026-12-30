import random,tempfile,subprocess,json,os,itertools
from pathlib import Path
rng=random.Random(284)
dirs=['a','b','src','a/deep','src/deep','foo x','b/a']
files=['x.log','y.txt','keep.txt','a1.js','a2.js','.hidden','foo x']
paths=[d+'/' for d in dirs]+[p for p in files if p not in dirs]+[d+'/'+p for d in dirs for p in files]
patterns=['a','b','src','x.log','*.log','a?.js','*.txt','foo x','*','/a','/src','a/*','src/*.txt','a/deep','a/deep/*','src/deep/*.log','*.hidden','?.log','*/x.log']
cases=[]
for _ in range(70):
 rules=[]
 for p in rng.choices(patterns,k=rng.randrange(1,11)):
  rules.append(('!' if rng.random()<.3 else '')+p+('/' if rng.random()<.2 else ''))
 cases.append(['\n'.join(rules),'\n'.join(paths)])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.audit(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
env={**os.environ,'GIT_CONFIG_GLOBAL':os.devnull,'GIT_CONFIG_SYSTEM':os.devnull,'GIT_CONFIG_NOSYSTEM':'1'}
with tempfile.TemporaryDirectory(prefix='review-b-ignore-') as d:
 root=Path(d);subprocess.run(['git','init','-q',d],env=env,check=True)
 for s in paths:
  p=root/s
  if s.endswith('/'):p.mkdir(parents=True,exist_ok=True)
  else:p.parent.mkdir(parents=True,exist_ok=True);p.touch()
 for (rules,_),rows in zip(cases,out):
  (root/'.gitignore').write_text(rules+'\n')
  result=subprocess.run(['git','-C',d,'-c','core.excludesFile='+os.devnull,'check-ignore','--no-index','-z','--stdin'],input=('\0'.join(s.rstrip('/') for s in paths)+'\0').encode(),env=env,stdout=subprocess.PIPE)
  assert result.returncode in [0,1]
  ignored=set(result.stdout.decode().split('\0'))-{''}
  expected=[s.rstrip('/') in ignored for s in paths]
  a=[r['ignored'] for r in rows]
  assert a==expected,(rules,[(s,x,y) for s,x,y in zip(paths,a,expected) if x!=y][:10])
print('PASS',len(cases)*len(paths),'independent local ephemeral git check-ignore results for randomized root patterns/negations/directories')
