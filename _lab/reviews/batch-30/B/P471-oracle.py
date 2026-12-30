from pathlib import Path
import numpy as np,csv,json
from scipy.spatial import ConvexHull,QhullError
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def contains(V,p):
 s=np.sign(sum(cross(a,b) for a,b in zip(V,np.roll(V,-1,axis=0))))
 return all(s*cross(b-a,p-a)>=-1e-12 for a,b in zip(V,np.roll(V,-1,axis=0)))
def hull_area(V):
 if len(V)<3:return 0.
 try:return ConvexHull(np.asarray(V)).volume
 except QhullError:return 0.
def intersection(A,B):
 V=[p for p in A if contains(B,p)]+[p for p in B if contains(A,p)]
 for a,b in zip(A,np.roll(A,-1,axis=0)):
  for c,d in zip(B,np.roll(B,-1,axis=0)):
   u,v=b-a,d-c;den=cross(u,v)
   if abs(den)<1e-15:continue
   t=cross(c-a,v)/den;s=cross(c-a,u)/den
   if -1e-12<=t<=1+1e-12 and -1e-12<=s<=1+1e-12:V.append(a+t*u)
 return hull_area(V)
R=json.loads(Path('evidence/raw.json').read_text());C=list(csv.DictReader(Path('evidence/metrics.csv').open()));assert len(R)==20 and len(C)==80
stats={}
for z in R:
 A=np.array(z['A']);B=np.array(z['B']);exact=intersection(A,B)
 assert abs(z['exact']-exact)<2e-12
 if len(z['intersection'])>=3:assert abs(hull_area(z['intersection'])-exact)<2e-12
 for r in z['rows']:
  n=r['n'];x,y=np.meshgrid((np.arange(n)+.5)/n,(np.arange(n)+.5)/n);pts=np.column_stack((x.ravel(),y.ravel()))
  def inside(V):
   u=np.roll(V,-1,axis=0)-V;w=pts[:,None,:]-V[None,:,:]
   sig=np.sign(np.sum(V[:,0]*np.roll(V,-1,axis=0)[:,1]-V[:,1]*np.roll(V,-1,axis=0)[:,0]))
   signs=sig*(u[None,:,0]*w[:,:,1]-u[None,:,1]*w[:,:,0])
   return np.all(signs>=-1e-12,axis=1)
  count=np.count_nonzero(inside(A)&inside(B));area=count/n**2;err=area-exact
  assert r['count']==count and abs(r['area']-area)<1e-15 and abs(r['error']-err)<2e-12
  c=C.pop(0);assert c['case']==z['id'] and int(c['grid'])==n and int(c['raster_count'])==count
  for k,v in [('polygon_area',exact),('raster_area',area),('signed_error',err),('absolute_error',abs(err))]:assert abs(float(c[k])-v)<2e-12
  stats.setdefault(n,[]).append(abs(err))
assert C==[]
print('PASS 20 independent segment intersections / retained vertices and SciPy convex-hull polygon areas, 80 vectorized raster coverage grids including exact edge/point touches, area and CSV parity')
print('Observed MAE', {n:float(np.mean(e)) for n,e in stats.items()})
