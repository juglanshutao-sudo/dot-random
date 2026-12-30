import math,json,gzip,hashlib,numpy as np
from scipy.spatial import cKDTree
from pathlib import Path
raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw.sha256').read_text().split()[0]
R=json.loads(raw);assert len(R)==24
maxdelta=0;wins=[0,0];total=0
for r in R:
 for method in ['dart','bridson']:
  s=r['seed'];pts=[];active=[];attempt=outside=close=removed=0;rad=r['r'];budget=r['budget']
  def random():
   global s
   s=(1664525*s+1013904223)%2**32;return s/2**32
  def try_point(q):
   global attempt,outside,close
   attempt+=1
   if any(x<0 or x>=1 for x in q):outside+=1;return False
   if any((x-q[0])**2+(y-q[1])**2<rad**2 for x,y in pts):close+=1;return False
   pts.append(q);active.append(len(pts)-1);return True
  try_point([random(),random()])
  if method=='dart':
   while attempt<budget:try_point([random(),random()])
  else:
   while active and attempt<budget:
    i=int(random()*len(active));x,y=pts[active[i]]
    count=0;ok=False
    while count<30 and attempt<budget:
     theta=random()*2*math.pi;rr=rad*math.sqrt(1+3*random());count+=1
     if try_point([x+rr*math.cos(theta),y+rr*math.sin(theta)]):ok=True;break
    if not ok and count==30:active.pop(i);removed+=1
  z=r[method];assert [attempt,outside,close,removed]==[z[k] for k in ['attempts','outside','close','removed']]
  assert len(pts)==len(z['points'])==attempt-outside-close
  delta=np.max(abs(np.array(pts)-np.array(z['points'])));maxdelta=max(delta,maxdelta);assert delta<1e-12
  tree=cKDTree(pts);minsep=tree.query(pts,k=2)[0][:,1].min() if len(pts)>1 else None
  probe=np.array([(x/20,y/20) for y in range(21) for x in range(21)]);d=tree.query(probe)[0]
  assert minsep is None or minsep>=rad-1e-12 and abs(minsep-z['min'])<1e-12
  assert abs(d.max()-z['gridMax'])<1e-12 and abs(d.mean()-z['gridMean'])<1e-12
  assert z['stop']==('active-empty' if method=='bridson' and not active else 'budget')
  total+=attempt
 wins[0]+=len(r['bridson']['points'])>len(r['dart']['points']);wins[1]+=r['bridson']['gridMax']<r['dart']['gridMax']
print('PASS 24 pairs full independent brute candidate pool',total,'attempts; cKDTree all point separation and coverage, max position delta',maxdelta,'Bridson wins count/coverage',wins)
