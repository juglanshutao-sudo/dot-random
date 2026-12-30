from pathlib import Path
import tempfile,subprocess,json,random,os,stat
rng=random.Random(73);Q=[];expect=[]
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'empty';f.touch()
 for j in range(220):
  init=f'{rng.randrange(512):03o}';os.chmod(f,int(init,8));rules=[];steps=[]
  for i in range(rng.randrange(1,10)):
   who=rng.choice(['u','g','o','a','ug','uo','go','ugo']);op=rng.choice('+=-');p=rng.choice(['r','w','x','rw','rx','wx','rwx']+([''] if op=='=' else []));r=who+op+p;rules.append(r)
   subprocess.run(['chmod',r,str(f)],check=True)
   steps.append({'rule':r,'mode':f'{stat.S_IMODE(f.stat().st_mode):03o}'})
  Q.append([init,','.join(rules)]);expect.append(steps)
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');let q=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(q.map(a=>M.run(...a))))"],input=json.dumps(Q).encode()))
for x,e in zip(out,expect):assert x['steps']==e and x['mode']==e[-1]['mode']
print('PASS',len(Q),'actual chmod/stat isolated temp files,',sum(map(len,expect)),'steps')
