import sys,json,subprocess,itertools
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
p=Path(sys.argv[1]).resolve()
js="const M=require('./core');let out=[];for(let A of M.shapes)for(let B of M.shapes){let a=A.p,b=B.p,s=M.sum(a,b),c=M.obstacle(a,b),checks=[];for(let x=-15;x<=15;x++)for(let y=-15;y<=15;y++)checks.push([M.contains(c,[x,y]),M.overlap(a,b,[x,y])]);out.push({a,b,s,c,area:[M.area2(s),M.area2(c)],checks})}console.log(JSON.stringify(out))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));assert len(data)==25
ts=np.array(list(itertools.product(range(-15,16),repeat=2)),dtype=int)
def hull(A,B,sign):
 pts=np.array(list(itertools.product(A,B)));pts=pts[:,0,:]+sign*pts[:,1,:];h=ConvexHull(pts);return pts[h.vertices],h
def area(p):return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,np.roll(p,-1,axis=0))))
def inside(poly,points):
 e=np.roll(poly,-1,axis=0)-poly;d=points[:,None,:]-poly
 w=e[:,0]*d[...,1]-e[:,1]*d[...,0];return np.all(w>=0,axis=1)|np.all(w<=0,axis=1)
def direct(A,B,T):
 # independent edge crossing/contact + vertex containment, in translated polygon
 A=np.array(A);B=np.array(B);r=np.zeros(len(T),bool)
 for a in A:r|=inside(B,a-T)
 for b in B:r|=inside(A,b+T)
 def cross(u,v):return u[...,0]*v[...,1]-u[...,1]*v[...,0]
 for a,b in zip(A,np.roll(A,-1,axis=0)):
  for c,d in zip(B,np.roll(B,-1,axis=0)):
   ct=c+T;dt=d+T
   u=cross(b-a,ct-a);v=cross(b-a,dt-a);w=cross(d-c,a-ct);z=cross(d-c,b-ct)
   proper=(u*v<0)&(w*z<0)
   def on(P,Q,R,C):return (C==0)&np.all((R-np.minimum(P,Q))>=0,axis=-1)&np.all((R-np.maximum(P,Q))<=0,axis=-1)
   r|=proper|on(a,b,ct,u)|on(a,b,dt,v)|on(ct,dt,a,w)|on(ct,dt,b,z)
 return r
for row in data:
 A,B=row['a'],row['b'];s,_=hull(A,B,1);c,h=hull(A,B,-1)
 assert {tuple(x) for x in s}=={tuple(x) for x in row['s']} and {tuple(x) for x in c}=={tuple(x) for x in row['c']}
 assert [int(area(s)),int(area(c))]==row['area']
 memberships=np.all(ts@h.equations[:,:2].T+h.equations[:,2]<=1e-9,axis=1)
 collisions=direct(A,B,ts);assert np.array_equal(memberships,collisions) and np.array_equal(np.array(row['checks']),np.column_stack([memberships,collisions]))
print('25 shape pairs, 24025 translation tests; SciPy/Qhull pair sums, exact integer polygon intersection and edge/vertex contact all match')
