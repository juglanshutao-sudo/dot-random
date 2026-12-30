import sys,json,subprocess,random
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==144
def generate(n,s,kind):
 def rnd(k):
  nonlocal s;s=(1664525*s+1013904223)%2**32;return s*k//2**32
 out=[]
 for i in range(n):
  x,y=rnd(101),rnd(101)
  if kind=='cluster':
   c=20 if i%2 else 80;x,y=c+rnd(25)-12,c+rnd(25)-12
  elif kind=='line':y=x
  out.append(dict(id=i,x=x,y=y))
 return out
def oracle(points,q):
 a=np.array([[p['x'],p['y']] for p in points]);z=np.array([q['x'],q['y']])
 d,i=cKDTree(a).query(z);ds=np.sum((a-z)**2,axis=1);best=min(range(len(points)),key=lambda j:(ds[j],points[j]['id']))
 assert abs(d*d-ds[best])<1e-7*max(1,ds[best])
 return points[best],int(ds[best])
def check(points,q,kd,lin):
 best,d=oracle(points,q)
 assert kd['point']==lin['point']==best and kd['distance2']==lin['distance2']==d
 assert lin['visits']==len(points) and kd['visits']==len(kd['visited'])==len(set(kd['visited']))
 assert set(kd['visited'])<=set(x['id'] for x in points) and best['id'] in kd['visited']
for row in rows:
 pts=generate(row['n'],row['seed'],row['type']);assert pts==row['p']
 for result in row['results']:check(pts,result['q'],result['kd'],result['linear'])
for k in ['uniform','cluster','line']:
 a=[x for r in rows if r['type']==k for x in r['results']];print(k,len(a),sum(x['kd']['visits'] for x in a),sum(x['linear']['visits'] for x in a))
cases=[];r=random.Random(561)
for n in [1,2,7,64,256,1000]:
 for _ in range(10):
  pts=[dict(id=i-7,x=r.randint(-1000,1000),y=r.randint(-1000,1000)) for i in range(n)]
  for q in [dict(x=0,y=0),dict(x=1000,y=-1000),dict(x=pts[0]['x'],y=pts[0]['y'])]:cases.append([pts,q])
cases.extend([[ [dict(id=i,x=0,y=0) for i in range(999,-1,-1)],dict(x=0,y=0)],[[dict(id=90,x=1,y=0),dict(id=-2,x=-1,y=0)],dict(x=0,y=0)]])
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([p,q])=>[m.nearest(p,q),m.linear(p,q)])))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for (pts,q),(k,l) in zip(cases,out):check(pts,q,k,l)
print('720 archived +',len(cases),'extra queries independently cKDTree and vector-distance tie oracle, exact point, distance and visit invariants')
