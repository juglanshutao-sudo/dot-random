from pathlib import Path
from fractions import Fraction as F
import json,numpy as np,math
R=json.loads(Path('evidence/raw.json').read_text());assert len(R)==48
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def intersect(a,b,c,d):
 u=(b[0]-a[0],b[1]-a[1]);v=(d[0]-c[0],d[1]-c[1]);den=u[0]*v[1]-u[1]*v[0]
 if den==0:return None
 p=(c[0]-a[0],c[1]-a[1]);t=(p[0]*v[1]-p[1]*v[0])/den;s=(p[0]*u[1]-p[1]*u[0])/den
 if 0<=t<=1 and 0<=s<=1:return (a[0]+t*u[0],a[1]+t*u[1])
def area(T,x,y):
 if not cross(*T):return 0.
 corners=[(F(x),F(y)),(F(x+1),F(y)),(F(x+1),F(y+1)),(F(x),F(y+1))]
 def inside(p):return all(cross(T[i],T[(i+1)%3],p)*cross(*T)>=0 for i in range(3))
 pts=set(p for p in T if x<=p[0]<=x+1 and y<=p[1]<=y+1)
 pts.update(p for p in corners if inside(p))
 for i in range(3):
  for j in range(4):
   p=intersect(T[i],T[(i+1)%3],corners[j],corners[(j+1)%4])
   if p is not None:pts.add(p)
 if len(pts)<3:return 0.
 cx=sum(x for x,y in pts)/len(pts);cy=sum(y for x,y in pts)/len(pts)
 pts=sorted(pts,key=lambda p:math.atan2(float(p[1]-cy),float(p[0]-cx)))
 return float(abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(pts,pts[1:]+pts[:1])))/2)
cache={};delta=0
for d in R:
 T=[tuple(map(F,p)) for p in d['t']];n=d['n'];i=d['id']
 if i not in cache:cache[i]=np.array([area(T,x,y) for y in range(16) for x in range(16)])
 truth=cache[i];delta=max(delta,abs(truth-np.array(d['truth'])).max());assert np.allclose(truth,d['truth'],atol=1e-12,rtol=0)
 Y,X=np.indices((16*n,16*n));px=(X+.5)/n;py=(Y+.5)/n;crosses=[]
 for a,b in zip(T,T[1:]+T[:1]):crosses.append((float(b[0]-a[0])*(py-float(a[1]))-float(b[1]-a[1])*(px-float(a[0])))*float(cross(*T))>=0)
 est=np.logical_and.reduce(crosses) if cross(*T) else np.zeros_like(X,dtype=bool)
 est=est.reshape(16,n,16,n).mean((1,3)).ravel()
 assert np.array_equal(est,d['estimate']);e=abs(truth-est)
 assert abs(e.mean()-d['mae'])<1e-12 and abs(e.max()-d['max'])<1e-12 and d['work']==256*n*n
print('PASS 48 full exact rational intersection vertex-hull coverage and vectorized subpixel classification; 12288 pixel outputs, max area delta',delta)
