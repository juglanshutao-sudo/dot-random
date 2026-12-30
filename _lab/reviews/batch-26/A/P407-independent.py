import json,sys,math,csv
from pathlib import Path
from fractions import Fraction as F
import numpy as np
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/raw.json').read_text())
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def inside(t,p):
 c=[cross(t[i],t[(i+1)%3],p)for i in range(3)];return all(x>=0 for x in c)or all(x<=0 for x in c)
def intersection(a,b,c,d):
 v=(b[0]-a[0],b[1]-a[1]);w=(d[0]-c[0],d[1]-c[1]);q=(c[0]-a[0],c[1]-a[1]);det=v[0]*w[1]-v[1]*w[0]
 if det==0:return None
 s=(q[0]*w[1]-q[1]*w[0])/det;t=(q[0]*v[1]-q[1]*v[0])/det
 return (a[0]+s*v[0],a[1]+s*v[1])if 0<=s<=1 and 0<=t<=1 else None
def area(t,x,y):
 if cross(*t)==0:return F(0)
 box=[(F(x),F(y)),(F(x+1),F(y)),(F(x+1),F(y+1)),(F(x),F(y+1))]
 points=set(q for q in t if x<=q[0]<=x+1 and y<=q[1]<=y+1)|set(q for q in box if inside(t,q))
 for i in range(3):
  for j in range(4):
   z=intersection(t[i],t[(i+1)%3],box[j],box[(j+1)%4])
   if z is not None:points.add(z)
 if len(points)<3:return 0
 cx=sum(q[0]for q in points)/len(points);cy=sum(q[1]for q in points)/len(points)
 points=sorted(points,key=lambda z:math.atan2(float(z[1]-cy),float(z[0]-cx)))
 return abs(sum(a[0]*b[1]-a[1]*b[0]for a,b in zip(points,points[1:]+points[:1])))/2
cache={}
for r in rows:
 t=[tuple(map(F,q))for q in r['t']];n=r['n']
 if r['id']not in cache:cache[r['id']]=np.array([float(area(t,x,y))for y in range(16)for x in range(16)])
 truth=cache[r['id']];assert np.max(abs(truth-r['truth']))<2e-12
 # exact signed edge test via integer coordinates scaled by 8*2n (all fixed inputs dyadic)
 T=np.array(r['t'])*16*n;T=T.astype(np.int64);d=cross(*T)
 Y,X=np.indices((16*n,16*n));points=np.stack((16*n*(X//n)+8*(2*(X%n)+1),16*n*(Y//n)+8*(2*(Y%n)+1)),axis=-1)
 if d==0:estimate=np.zeros(256)
 else:
  mask=np.ones(X.shape,dtype=bool)
  for i in range(3):
   a=T[i];b=T[(i+1)%3];v=points-a;z=(b[0]-a[0])*v[...,1]-(b[1]-a[1])*v[...,0];mask&=(z*np.sign(d)>=0)
  estimate=mask.reshape(16,n,16,n).mean((1,3)).ravel()
 assert np.array_equal(estimate,r['estimate'])
 e=abs(truth-estimate);assert abs(e.mean()-r['mae'])<1e-12 and abs(e.max()-r['max'])<1e-12 and r['work']==256*n*n
assert len(rows)==48
for a,r in zip(csv.DictReader((p/'evidence/metrics.csv').open()),rows):
 assert int(a['case'])==r['id'] and float(a['n'])==r['n'] and float(a['mae'])==r['mae'] and float(a['max'])==r['max'] and float(a['work'])==r['work']
print(len(rows),'raw sets',sum(r['work']for r in rows),'sample coordinates, Fraction independent polygon vertex intersection area and exact edge counts all pixels/MAE/max/CSV PASS')
