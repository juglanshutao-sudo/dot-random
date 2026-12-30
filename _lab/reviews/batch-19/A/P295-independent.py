import json,sys,math,csv,subprocess
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/raw.json').read_text())
def check(m,seed,n,r,budget=10000):
 state=seed&0xffffffff
 def val():
  nonlocal state
  state=(state*1664525+1013904223)&0xffffffff
  return state/4294967296
 pts=[];ct=0;at=0
 while len(pts)<n and at<budget:
  q=[val(),val()];at+=1
  if r:
   dist=np.sum((np.array(pts).reshape(-1,2)-q)**2,axis=1)
   bad=np.flatnonzero(dist<r*r)
   ct+=int(bad[0])+1 if len(bad) else len(pts)
   if len(bad):continue
  pts.append(q)
 assert pts==m['points'] and at==m['attempts'] and ct==m['checks']
 assert m['rejected']==at-len(pts) and m['success']==(len(pts)==n)
 d=cdist(pts,pts);np.fill_diagonal(d,np.inf);nn=d.min(axis=1)
 if len(pts)>1:
  assert abs(nn.min()-m['min'])<1e-14 and abs(nn.mean()-m['meanNN'])<1e-14
  assert nn.min()>=r-1e-15
 else: assert m['min'] is None and m['meanNN'] is None
 grid=np.array([[x/20,y/20] for y in range(21) for x in range(21)]);g=cdist(grid,pts).min(axis=1)
 assert abs(g.mean()-m['gridMean'])<1e-14 and abs(g.max()-m['gridMax'])<1e-14
for r in rows:
 assert r['r']==r['alpha']/math.sqrt(r['n'])
 for k in ['uniform','disk']:check(r[k],r['seed'],r['n'],0 if k=='uniform' else r['r'])
assert len(rows)==36
for a,r in zip(csv.DictReader((p/'evidence/experiment.csv').open()),[(r,k) for r in rows for k in ['uniform','disk']]):
 b,k=r;m=b[k]
 vals=dict(n=b['n'],alpha=b['alpha'],r=b['r'],seed=b['seed'],success=str(m['success']).lower(),method=k,N=len(m['points']),attempts=m['attempts'],rejected=m['rejected'],checks=m['checks'],min=m['min'],meanNN=m['meanNN'],gridMax=m['gridMax'],gridMean=m['gridMean'])
 for key,v in vals.items():assert a[key]==v if isinstance(v,str) else (a[key]=='' if v is None else float(a[key])==v)
print('all',len(rows)*2,'samplings and 441-cell coverage; exact ordered points/attempt/checks; paired',sum(r['disk']['success'] for r in rows),'min better',sum(r['disk']['success'] and r['disk']['min']>r['uniform']['min'] for r in rows),'coverage better',sum(r['disk']['success'] and r['disk']['gridMax']<r['uniform']['gridMax'] for r in rows))
cases=[(0,1,0,1),(4294967295,100,0,100),(0,100,.9,20),(1,20,.1,100),(2,80,.5,1000)]
extra=json.loads(subprocess.check_output(['node','-e',"const m=require('./core.js');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>m.sample(...x))))",json.dumps(cases)],cwd=p))
for m,args in zip(extra,cases):check(m,*args)
print('edge cases',len(cases),'PASS')
