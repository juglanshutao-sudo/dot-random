import sys,json,math,csv
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())['rows'];assert len(rows)==32
def shape(kind,seed):
 def rnd():
  nonlocal seed;seed=(1664525*seed+1013904223)%2**32;return seed/2**32
 cx,cy,t,w,h=15+rnd()*2,15+rnd()*2,rnd()*math.pi,11+rnd()*9,3+rnd()*8
 v=[[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]] if kind==0 else [[-w/2,-h/2],[w/2,-h/2],[(rnd()-.5)*w,h/2]]
 return np.array(v)@np.array([[math.cos(t),math.sin(t)],[-math.sin(t),math.cos(t)]])+[cx,cy]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def inside(poly,pt):
 v=[cross(b-a,pt-a) for a,b in zip(poly,np.roll(poly,-1,axis=0))]
 return min(v)>=-1e-12 or max(v)<=1e-12
def intersection(poly,x,y):
 square=np.array([[x,y],[x+1,y],[x+1,y+1],[x,y+1]])
 candidates=[v for v in poly if x-1e-12<=v[0]<=x+1+1e-12 and y-1e-12<=v[1]<=y+1+1e-12]+[v for v in square if inside(poly,v)]
 for a,b in zip(poly,np.roll(poly,-1,axis=0)):
  r=b-a
  for c,d in zip(square,np.roll(square,-1,axis=0)):
   s=d-c;den=cross(r,s)
   if abs(den)<1e-14:continue
   t=cross(c-a,s)/den;u=cross(c-a,r)/den
   if -1e-12<=t<=1+1e-12 and -1e-12<=u<=1+1e-12:candidates.append(a+t*r)
 if len(candidates)<3:return 0.
 pts=np.array(candidates);center=np.mean(pts,axis=0);pts=pts[np.argsort(np.arctan2(pts[:,1]-center[1],pts[:,0]-center[0]))]-center
 return min(1,abs(sum(cross(a,b) for a,b in zip(pts,np.roll(pts,-1,axis=0))))/2)
def exact(poly):
 lo=np.floor(np.min(poly,axis=0)).astype(int);hi=np.ceil(np.max(poly,axis=0)).astype(int);a=np.zeros((32,32))
 for y in range(max(0,lo[1]),min(32,hi[1])):
  for x in range(max(0,lo[0]),min(32,hi[0])):a[y,x]=intersection(poly,x,y)
 return a
def raster(poly,k):
 # vectorized cross-product containment using raster center coordinates
 a=np.zeros((32,32));lo=np.floor(np.min(poly,axis=0)).astype(int).clip(0,32);hi=np.ceil(np.max(poly,axis=0)).astype(int).clip(0,32)
 xs=(np.arange(lo[0]*k,hi[0]*k)+.5)/k
 for j in range(lo[1],hi[1]):
  ys=((np.arange(k)+.5)/k+j)[:,None]
  ok=np.ones((k,len(xs)),bool)
  for u,v in zip(poly,np.roll(poly,-1,axis=0)):
   ok&=(v[0]-u[0])*(ys-u[1])-(v[1]-u[1])*(xs-u[0])>=-1e-12
  a[j,lo[0]:hi[0]]=ok.reshape(k,hi[0]-lo[0],k).sum(axis=(0,2))/k**2
 return a
for r in rows:
 poly=shape(r['kind'],r['seed']);e=exact(poly);edges=(e>1e-9)&(e<1-1e-9)
 assert int(edges.sum())==r['edgeN'];assert abs(e.sum()-abs(sum(cross(a,b) for a,b in zip(poly,np.roll(poly,-1,axis=0))))/2)<1e-9
 for k in [1,4,8,64]:
  a=raster(poly,k);err=abs(a-e)
  if k==64:assert abs(err.mean()-r['ref64mae'])<1e-10
  else:
   for name,v in [('mae',err.mean()),('edge',err[edges].mean()),('area',abs(a.sum()-e.sum()))]:
    assert abs(r[name+str(k)]-v)<1e-9,(r['seed'],r['kind'],k,name,r[name+str(k)],v)
csvrows=list(csv.DictReader((p/'evidence/experiment.csv').open()))
for a,b in zip(csvrows,rows):assert all(float(a[k])==v for k,v in b.items())
assert len(csvrows)==len(rows)
print('32 seed/kind shapes, exact cell areas via intersection candidates (not clipping), vectorized 1/4/8/64 sample reference, all metrics and area conservation')
print('4v1',sum(r['edge4']<r['edge1']-1e-12 for r in rows),'8v1',sum(r['edge8']<r['edge1']-1e-12 for r in rows),'8v4',sum(r['edge8']<r['edge4']-1e-12 for r in rows),'max64MAE',max(r['ref64mae'] for r in rows))
