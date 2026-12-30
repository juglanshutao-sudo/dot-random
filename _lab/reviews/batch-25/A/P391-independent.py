import sys,json,gzip,hashlib,math,csv,subprocess
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy.spatial.distance import cdist
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest() in (p/'evidence/raw.sha256').read_text();rows=json.loads(raw)
def check(m,r,budget,seed,method):
 s=seed;P=[];active=[];cells=defaultdict(list);cell=r/math.sqrt(2);ct=dict(attempts=0,outside=0,close=0,checks=0,lookups=0,removed=0)
 def U():
  nonlocal s
  s=(1664525*s+1013904223)%2**32;return s/2**32
 def insert(q):
  ct['attempts']+=1
  if not all(0<=v<1 for v in q):ct['outside']+=1;return False
  x,y=[math.floor(v/cell)for v in q]
  # independent all-point Euclidean distance acceptance plus ordered cell occupancy to count actual checks/lookups
  ds=np.sum((np.array(P).reshape(-1,2)-q)**2,axis=1);bad=set(np.flatnonzero(ds<r*r));stop=False
  for yy in range(y-2,y+3):
   for xx in range(x-2,x+3):
    ct['lookups']+=1
    for i in cells.get((xx,yy),[]):
     ct['checks']+=1
     if i in bad:stop=True;break
    if stop:break
   if stop:break
  assert bool(bad)==stop
  if bad:ct['close']+=1;return False
  cells[x,y].append(len(P))
  if method=='bridson':active.append(len(P))
  P.append(q);return True
 insert([U(),U()])
 if method=='dart':
  while ct['attempts']<budget:insert([U(),U()])
 else:
  while active and ct['attempts']<budget:
   ai=int(U()*len(active));q=P[active[ai]];ok=False;tries=0
   for j in range(30):
    if ct['attempts']>=budget:break
    angle=2*math.pi*U();rad=r*math.sqrt(1+3*U());tries+=1
    if insert([q[0]+rad*math.cos(angle),q[1]+rad*math.sin(angle)]):ok=True;break
   if not ok and tries==30:active.pop(ai);ct['removed']+=1
 assert np.allclose(P,m['points'],atol=1e-12,rtol=0) and len(P)==len(m['points'])
 for k,v in ct.items():assert m[k]==v,(method,r,budget,seed,k,m[k],v)
 assert m['stop']==('active-empty'if method=='bridson'and not active else 'budget')
 d=cdist(P,P);np.fill_diagonal(d,np.inf)
 if len(P)>1:assert abs(d.min()-m['min'])<1e-12 and d.min()>=r-1e-12
 else:assert m['min']is None
 xy=np.array([[x/20,y/20]for y in range(21)for x in range(21)]);z=cdist(xy,P).min(1)
 assert abs(z.max()-m['gridMax'])<1e-12 and abs(z.mean()-m['gridMean'])<1e-12
for r in rows:
 for k in ['dart','bridson']:check(r[k],r['r'],r['budget'],r['seed'],k)
assert len(rows)==24
for a,(r,k) in zip(csv.DictReader((p/'evidence/experiment.csv').open()),[(r,k)for r in rows for k in ['dart','bridson']]):
 m=r[k];v=dict(radius=r['r'],budget=r['budget'],seed=r['seed'],method=k,N=len(m['points']),**{z:m[z]for z in ['attempts','outside','close','checks','lookups','removed','stop','min','gridMax','gridMean']})
 for z,b in v.items():assert a[z]==b if isinstance(b,str)else(a[z]==''if b is None else abs(float(a[z])-b)<5.1e-9)
extra=[(k,r,b,s)for k in ['dart','bridson']for r,b,s in [(1,1,0),(1,100,4294967295),(.06,1,0),(.16,41,1)]]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.sample(...x))))",json.dumps(extra)],cwd=p))
for m,(k,r,b,s)in zip(data,extra):check(m,r,b,s,k)
print(len(rows),'pairs+',len(data),'edges independent LCG, all-distance/tree-cell counts, all accepted coordinates/stop/cdist 441 probes/CSV PASS')
