from pathlib import Path
from matplotlib.path import Path as MPath
import numpy as np
import sys,json,math
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())['rows']
assert len(rows)==32
def poly(seed,kind):
 v=seed
 def rand():
  nonlocal v
  v=(1664525*v+1013904223)%2**32
  return v/2**32
 cx=15+2*rand();cy=15+2*rand();t=math.pi*rand();w=11+9*rand();h=3+8*rand()
 pts=[(-w/2,-h/2),(w/2,-h/2)]
 pts+=([(w/2,h/2),(-w/2,h/2)] if kind==0 else [((rand()-.5)*w,h/2)])
 return np.array([(cx+x*math.cos(t)-y*math.sin(t),cy+x*math.sin(t)+y*math.cos(t)) for x,y in pts])
def exact_integral(pts,x,y):
 # Integrate clipped vertical extent analytically over linear pieces, using cell-specific knot positions.
 edges=list(zip(pts,np.roll(pts,-1,axis=0)));knots=[x,x+1]
 for a,b in edges:
  if x<a[0]<x+1:knots.append(a[0])
  for yy in (y,y+1):
   if min(a[1],b[1])<yy<max(a[1],b[1]):
    xx=a[0]+(b[0]-a[0])*(yy-a[1])/(b[1]-a[1])
    if x<xx<x+1:knots.append(xx)
 knots=sorted(set(knots))
 answer=0.
 for a,b in zip(knots,knots[1:]):
  if b-a<1e-12:continue
  xx=(a+b)/2
  ys=[u[1]+(v[1]-u[1])*(xx-u[0])/(v[0]-u[0]) for u,v in edges if min(u[0],v[0])<xx<max(u[0],v[0])]
  if len(ys)>=2:answer+=(b-a)*max(0,min(y+1,max(ys))-max(y,min(ys)))
 return answer
def sampled(path,k,x,y):
 z=(np.arange(k)+.5)/k
 X,Y=np.meshgrid(x+z,y+z)
 return path.contains_points(np.c_[X.ravel(),Y.ravel()]).mean()
maxdelta=0.
for row in rows:
 pts=poly(row['seed'],row['kind'])
 path=MPath(np.vstack([pts,pts[0]]))
 area=np.zeros((32,32));grids={k:np.zeros((32,32)) for k in (1,4,8,64)}
 for y in range(max(0,int(pts[:,1].min())),min(32,math.ceil(pts[:,1].max()))):
  for x in range(max(0,int(pts[:,0].min())),min(32,math.ceil(pts[:,0].max()))):
   a=exact_integral(pts,x,y);area[y,x]=a
   for k in grids:grids[k][y,x]=0 if a<1e-12 else 1 if a>1-1e-12 else sampled(path,k,x,y)
 edge=(area>1e-9)&(area<1-1e-9)
 assert row['edgeN']==edge.sum(),(row['seed'],row['kind'],edge.sum())
 for k,g in grids.items():
  delta=np.abs(area-g)
  vals={'ref64mae':delta.mean()} if k==64 else {'mae'+str(k):delta.mean(),'edge'+str(k):delta[edge].mean(),'area'+str(k):abs(area.sum()-g.sum())}
  for name,val in vals.items():
   d=abs(row[name]-val);maxdelta=max(maxdelta,d);assert d<2e-9,(row['seed'],row['kind'],name,row[name],val)
print('32 independent piecewise vertical area-integral / Matplotlib polygon sampling rows match, max absolute metric discrepancy',maxdelta)
