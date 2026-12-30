import sys,json,csv,math,itertools
from fractions import Fraction as F
import numpy as np
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def signed(a):return sum(x[0]*y[1]-x[1]*y[0] for x,y in zip(a,a[1:]+a[:1]))/2
def rational(a):return [tuple(F(str(v)) for v in x) for x in a]
def contains(poly,q):
    s=1 if signed(poly)>0 else -1
    return all(s*cross(a,b,q)>=0 for a,b in zip(poly,poly[1:]+poly[:1]))
def intersection(a,b):
    # Independent exact rational segment intersections, vertex inclusion, monotone hull.
    A=rational(a);B=rational(b);pts={q for q in A if contains(B,q)}|{q for q in B if contains(A,q)}
    def det(a,b):return a[0]*b[1]-a[1]*b[0]
    def sub(a,b):return (a[0]-b[0],a[1]-b[1])
    for u,v in zip(A,A[1:]+A[:1]):
        U=sub(v,u)
        for w,z in zip(B,B[1:]+B[:1]):
            V=sub(z,w);d=det(U,V);W=sub(w,u)
            if d:
                t=det(W,V)/d;s=det(W,U)/d
                if 0<=t<=1 and 0<=s<=1:pts.add((u[0]+t*U[0],u[1]+t*U[1]))
    points=sorted(pts)
    if len(points)<3:return 0.,points
    halves=[]
    for seq in (points,points[::-1]):
        h=[]
        for q in seq:
            while len(h)>=2 and cross(h[-2],h[-1],q)<=0:h.pop()
            h.append(q)
        halves.append(h)
    hull=halves[0][:-1]+halves[1][:-1]
    return float(abs(signed(hull))),hull
def raster(A,B,n):
    x=(np.arange(n)+.5)/n;X,Y=np.meshgrid(x,x);inside=np.ones((n,n),dtype=bool)
    for a in (A,B):
        s=1 if signed(a)>0 else -1
        for (x0,y0),(x1,y1) in zip(a,a[1:]+a[:1]):
            inside&=(s*((x1-x0)*(Y-y0)-(y1-y0)*(X-x0))>=-1e-12)
    return inside.ravel().astype(int).tolist()
def verify(r):
    exact,h=intersection(r['A'],r['B']);assert abs(exact-r['exact'])<1e-11
    actual=r['intersection']
    assert abs(abs(signed(actual))-exact)<1e-11
    if h:
        # Every hull vertex appears in the candidate's boundary, with possible collinear extra vertices.
        assert all(any(math.dist(v,a)<1e-10 for a in actual) for v in h),(r['id'],h,actual)
    else:assert not actual
    for row in r['rows']:
        n=row['n'];cells=raster(r['A'],r['B'],n)
        assert sum(cells)==row['count'];assert row['area']==sum(cells)/(n*n)
        assert abs(row['error']-(row['area']-exact))<1e-11
    return exact
if __name__=='__main__':
    R=json.loads((p/'evidence/raw.json').read_text());assert len(R)==20
    # independently reproduce 12 seed-generated pairs.
    s=471
    def rand():
        global s
        s=(1664525*s+1013904223)%2**32;return s/2**32
    def polygon():
        cx=.29+rand()*.42;cy=.29+rand()*.42;rx=.13+rand()*.15;ry=.13+rand()*.15;n=3+int(rand()*5);phase=rand()*2*math.pi
        return [[cx+rx*math.cos(phase+k*2*math.pi/n),cy+ry*math.sin(phase+k*2*math.pi/n)] for k in range(n)]
    for r in R[8:]:
        for k in ('A','B'): np.testing.assert_allclose(r[k],polygon(),atol=2e-15,rtol=0)
    csvrows=list(csv.DictReader((p/'evidence/metrics.csv').open()));assert len(csvrows)==80
    for i,r in enumerate(R):
        exact=verify(r)
        for j,d in enumerate(r['rows']):
            want=dict(case=r['id'],grid=d['n'],polygon_area=r['exact'],raster_count=d['count'],raster_area=d['area'],signed_error=d['error'],absolute_error=abs(d['error']))
            got=csvrows[i*4+j];assert got['case']==r['id']
            assert all(float(got[k])==v for k,v in want.items() if k!='case')
    # Alternate orientation / argument order, exact containment and edge cases; all actual pixel decisions.
    extra=[]
    for r in R:extra.extend([(r['B'],r['A'][::-1],n) for n in (16,128)])
    actual=candidate(p,'const m=require("./core.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(([A,B,n])=>{let p=m.clip(A,B),r=m.raster(A,B,n);return {A,B,intersection:p,exact:m.area(p),rows:[{n,count:r.count,area:r.area,error:r.area-m.area(p)}],cells:r.cells}})))')
    for i,r in enumerate(actual):
        r['id']=str(i);verify(r);A,B,n=extra[i];assert raster(A,B,n)==r['cells']
    up=sum(abs(b['error'])>abs(a['error'])+1e-12 for x in R for a,b in zip(x['rows'],x['rows'][1:]))
    print('PASS',sha(p),'20 rational hull intersections,80 archive counts and CSV,40 alternate orientation/order full rasters, seed regenerated, nonmonotone absolute error steps',up)
