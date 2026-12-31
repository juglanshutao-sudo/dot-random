from common import *
import numpy as np,math
from fractions import Fraction as F
def ds(p,a,b):
 # squared Euclidean point-segment distance using exact rational clipped scalar projection.
 u=[p[i]-a[i] for i in (0,1)];v=[b[i]-a[i] for i in (0,1)];dd=sum(x*x for x in v)
 t=F(sum(x*y for x,y in zip(u,v)),dd) if dd else F(0);t=max(F(0),min(F(1),t));return sum((x-t*y)**2 for x,y in zip(u,v))
def cross(a,b,c):
 return a[0]*(b[1]-c[1])+b[0]*(c[1]-a[1])+c[0]*(a[1]-b[1])
def crossings(p):
 # Parametric segment intersection, strict interiors only, excluding adjacent.
 result=0
 for i in range(len(p)-1):
  ax,ay=p[i];ux,uy=p[i+1][0]-ax,p[i+1][1]-ay
  for j in range(i+2,len(p)-1):
   bx,by=p[j];vx,vy=p[j+1][0]-bx,p[j+1][1]-by
   det=ux*vy-uy*vx
   if not det:continue
   dx,dy=bx-ax,by-ay;s=F(dx*vy-dy*vx,det);t=F(dx*uy-dy*ux,det)
   if 0<s<1 and 0<t<1:result+=1
 return result
def ref(p,k):
 n=len(p);vw=list(range(n));floor=0;vc=0
 while len(vw)>k:
  c=[(max(floor,abs(cross(p[a],p[b],p[c]))),b) for a,b,c in zip(vw,vw[1:],vw[2:])]
  vc+=len(c);floor,j=min(c);vw.remove(j)
 # Split gaps with exact farthest point stored once in priority queue; tie by original index.
 import heapq
 q=[];keep={0,n-1}
 def add(l,r):
  if r-l<=1:return
  val,j=max((ds(p[i],p[l],p[r]),-i) for i in range(l+1,r));heapq.heappush(q,(-val,-j,l,r))
 add(0,n-1);rc=0
 while len(keep)<k:
  rc+=n-len(keep);_,j,l,r=heapq.heappop(q);keep.add(j);add(l,j);add(j,r)
 rdp=sorted(keep)
 def info(ke,checks):
  q=[p[i] for i in ke]
  # vectorized independent floating point segment projection gives metrics.
  a=np.array(q[:-1]);v=np.diff(q,axis=0);P=np.array(p)[:,None,:]-a
  L=np.sum(v*v,axis=1);t=np.divide(np.einsum('ijk,jk->ij',P,v),L,out=np.zeros((n,len(v))),where=L>0).clip(0,1)
  d=np.min(np.linalg.norm(P-t[:,:,None]*v,axis=2),axis=1)
  return dict(keep=ke,checks=checks,max=float(d.max()),mean=float(d.mean()),cross=crossings(q))
 return dict(originalCross=crossings(p),vw=info(vw,vc),rdp=info(rdp,rc))
def check(p,k,r):
 e=ref(p,k);assert r['originalCross']==e['originalCross'];err=0
 for m in ['vw','rdp']:
  for k in ['keep','checks','cross']:assert r[m][k]==e[m][k]
  for k in ['max','mean']:err=max(err,abs(r[m][k]-e[m][k]));assert err<1e-10
 return err
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='838d63fa5264c065b106551eda80d45b9780deee250ee349302352fcc4f27a24';raw=json.loads((p/'evidence/raw.json').read_text());assert len(raw)==40
 rng=random.Random(615);cases=[]
 for _ in range(32):
  n=rng.randrange(3,32);q=[[rng.randrange(-10,11),rng.randrange(-10,11)] for _ in range(n)];cases.append([q,rng.randrange(2,n+1)])
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([p,k])=>({p,k,...M.compare(p,k)}))))')
 errors=[check(r['p'],r['k'],r) for r in raw+got];print('PASS 40 archive +32 new, exact Fraction priority gap splitting, VW effective area and parametric intersections; max metric diff',max(errors))
