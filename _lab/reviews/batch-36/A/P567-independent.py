from common import *
import numpy as np,itertools,math
from fractions import Fraction as F
def cert(pts,c):
 # KKT sufficiency: feasible circle, with center a convex combo of active boundary points.
 # Recover exact rational certificate by solving only boundary support (not all candidate circles).
 z=np.array(pts,float);q=np.array([c['x'],c['y']]);rad=c['r']
 d=np.sum((z-q)**2,axis=1);assert np.max(d)<=rad*rad+1e-7
 active=list(dict.fromkeys(tuple(x) for x,dd in zip(pts,d) if abs(dd-rad*rad)<1e-7));assert active
 def check(x,y,rsq):
  if any((F(u)-x)**2+(F(v)-y)**2>rsq for u,v in pts): return False
  if max(abs(float(x)-q[0]),abs(float(y)-q[1]),abs(math.sqrt(rsq)-rad))>=1e-8:return False
  return True
 for p in active:
  if check(F(p[0]),F(p[1]),F(0)):return 1
 for a,b in itertools.combinations(active,2):
  x=F(a[0]+b[0],2);y=F(a[1]+b[1],2);rsq=(x-a[0])**2+(y-a[1])**2
  if check(x,y,rsq):return 2
 for a,b,d in itertools.combinations(active,3):
  ux,uy=b[0]-a[0],b[1]-a[1];vx,vy=d[0]-a[0],d[1]-a[1];det=ux*vy-uy*vx
  if det==0:continue
  # Barycentric circumcenter using squared norm Gram linear equations.
  A=ux*ux+uy*uy;B=ux*vx+uy*vy;C=vx*vx+vy*vy;D=A*C-B*B
  s=F(A*C-B*C,2*D);t=F(A*C-B*A,2*D)
  if s<0 or t<0 or s+t>1:continue
  x=a[0]+s*ux+t*vx;y=a[1]+s*uy+t*vy;rr=(x-a[0])**2+(y-a[1])**2
  if check(x,y,rr):return 3
 raise AssertionError((pts,c,active))
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='d4e468a9b9d336b9617d9d0db1741f5640b0aa82da5616dad6605cb452028d1a'
 raw=json.loads((p/'evidence/raw.json').read_text());assert len(raw)==180
 rng=random.Random(567);cases=[([[-50,-50],[50,50],[-49,-48],[0,0]],1),([[0,0],[2,0],[1,2]],7),([[3,-2]]*30,4294967295)]
 for _ in range(100):
  n=rng.randint(1,30);pts=[[rng.randint(-50,50),rng.randint(-50,50)] for _ in range(n)];cases.append([pts,rng.randrange(2**32)])
 got=candidate(p,'const C=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([p,s])=>({p,...C.compare(p,s)}))))')
 cs={}
 for r in raw+got:
  for k in ['inc','ex']:
   n=cert(r['p'],r[k]['c']);cs[n]=cs.get(n,0)+1
 print('PASS 180 archive +103 extra cases; exact rational active-point feasibility and KKT certificates',cs)
