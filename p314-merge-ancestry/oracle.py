import tempfile,subprocess,os,json,random,itertools
from pathlib import Path
root=Path(__file__).parent
env=dict(os.environ,GIT_AUTHOR_NAME='Synthetic',GIT_AUTHOR_EMAIL='synthetic@example.invalid',GIT_COMMITTER_NAME='Synthetic',GIT_COMMITTER_EMAIL='synthetic@example.invalid',GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL='/dev/null')
rows=[]
graphs=[{'R':[],'A':['R'],'B':['R'],'X':['A','B'],'Y':['B','A']},{'R':[],'S':[],'A':['R'],'B':['S'],'C':['A','B']}]
rng=random.Random(12)
for _ in range(8):
 g={}
 for i in range(8):
  ps=rng.sample(list(g),rng.randrange(min(3,i)+1))
  g['N'+str(i)]=ps
 graphs.append(g)
with tempfile.TemporaryDirectory() as td:
 def git(*args,input=None,check=True):return subprocess.run(['git','-C',td,*args],input=input,text=True,capture_output=True,check=check,env=env)
 git('init','-q');tree=git('mktree',input='').stdout.strip()
 for j,g in enumerate(graphs):
  ids={};src='\n'.join(k+': '+' '.join(ps) for k,ps in g.items())
  for k,ps in g.items():
   args=[a for p in ps for a in ('-p',ids[p])]
   ids[k]=git('commit-tree',tree,*args,'-m',f'{j}/{k}').stdout.strip()
  rev={v:k for k,v in ids.items()}
  for a,b in itertools.product(g,repeat=2):
   r=git('merge-base','--all',ids[a],ids[b],check=False);assert r.returncode in (0,1)
   rows.append([src,a,b,sorted(rev[x] for x in r.stdout.split())])
out=json.loads(subprocess.check_output(['node','-e',"const G=require('./model.js');let fs=require('fs'),rows=JSON.parse(fs.readFileSync(0,'utf8'));console.log(JSON.stringify(rows.map(([s,a,b])=>G.solve(s,a,b).bases.sort())))"],cwd=root,input=json.dumps(rows),text=True))
assert all(r[-1]==v for r,v in zip(rows,out))
print(f'PASS {len(rows)} actual git merge-base --all cases in isolated temporary synthetic repository')
