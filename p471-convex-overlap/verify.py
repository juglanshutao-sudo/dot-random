import json,math
import numpy as np
raw=json.load(open('evidence/raw.json'))
def inside(poly,points):
 # Winding parity by ray crossings, plus distance to segment for boundary.
 p=np.asarray(points,float).reshape(-1,2);x,y=p.T;v=np.zeros(len(p),bool);boundary=np.zeros(len(p),bool)
 for a,b in zip(poly,poly[1:]+poly[:1]):
  a=np.asarray(a);b=np.asarray(b);d=b-a
  if d[1]:v^=((a[1]>y)!=(b[1]>y))&(x<a[0]+(y-a[1])*d[0]/d[1])
  t=((p-a)@d)/np.dot(d,d);nearest=a+np.clip(t,0,1)[:,None]*d
  # equivalent cross-unit tolerance for finite presets, use geometric distance 1e-11.
  boundary|=np.sum((p-nearest)**2,axis=1)<=1e-22
 return v|boundary
def hull(points):
 p=sorted(set(tuple(round(v,14) for v in u) for u in points))
 if len(p)<3:return p
 def turn(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
 def half(q):
  h=[]
  for v in q:
   while len(h)>1 and turn(h[-2],h[-1],v)<=1e-13:h.pop()
   h.append(v)
  return h[:-1]
 return half(p)+half(p[::-1])
def intersect_area(a,b):
 # Exact combinatorial characterization: convex intersection vertices consist of contained input vertices and edge crossings.
 pts=[v for v,ok in zip(a,inside(b,a)) if ok]+[v for v,ok in zip(b,inside(a,b)) if ok]
 for x,y in zip(a,a[1:]+a[:1]):
  x=np.array(x);d=np.array(y)-x
  for u,v in zip(b,b[1:]+b[:1]):
   u=np.array(u);e=np.array(v)-u;M=np.column_stack((d,-e))
   if abs(np.linalg.det(M))<1e-13:continue
   t,w=np.linalg.solve(M,u-x)
   if -1e-12<=t<=1+1e-12 and -1e-12<=w<=1+1e-12:pts.append((x+t*d).tolist())
 h=hull(pts)
 return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(h,h[1:]+h[:1])))/2
for x in raw:
 a,b=x['A'],x['B'];assert abs(intersect_area(a,b)-x['exact'])<1e-11,(x['id'],intersect_area(a,b),x['exact'])
 for row in x['rows']:
  n=row['n'];xy=(np.arange(n)+.5)/n;xx,yy=np.meshgrid(xy,xy);pts=np.column_stack((xx.ravel(),yy.ravel()))
  got=int(np.count_nonzero(inside(a,pts)&inside(b,pts)))
  assert row['count']==got,(x['id'],n,got,row['count'])
for i,n in enumerate([16,32,64,128]):
 e=[abs(x['rows'][i]['error']) for x in raw]
 print(n,'mean abs',np.mean(e),'max',max(e))
ups=sum(abs(b['error'])>abs(a['error'])+1e-12 for x in raw for a,b in zip(x['rows'],x['rows'][1:]))
print('adjacent resolution increases in abs error',ups)
print('PASS 20 independent candidate-vertex convex hull intersections, 80 independent ray parity raster counts')
