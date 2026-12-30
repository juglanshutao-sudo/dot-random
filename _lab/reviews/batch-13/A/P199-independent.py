import sys,json,csv,collections,itertools,subprocess
from fractions import Fraction as F
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]).resolve()
samples=np.array(list(itertools.product(np.arange(1,120,2),repeat=2)),dtype=np.int64)
def area(p):return sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))
def orient(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def winding(poly):
 poly=np.array(poly)*4;w=np.zeros(len(samples),int);boundary=np.zeros(len(samples),bool)
 for a,b in zip(poly,np.roll(poly,-1,axis=0)):
  d=b-a;q=samples-a;cross=d[0]*q[:,1]-d[1]*q[:,0]
  boundary|=(cross==0)&(np.sum((samples-a)*(samples-b),axis=1)<=0)
  w+=((a[1]<=samples[:,1])&(b[1]>samples[:,1])&(cross>0)).astype(int)
  w-=((b[1]<=samples[:,1])&(a[1]>samples[:,1])&(cross<0)).astype(int)
 return w!=0,boundary
def triangle(poly):
 poly=np.array(poly)*4;signs=[];boundary=np.zeros(len(samples),bool)
 for a,b in zip(poly,np.roll(poly,-1,axis=0)):
  d=b-a;q=samples-a;cross=d[0]*q[:,1]-d[1]*q[:,0];signs.append(cross)
  boundary|=(cross==0)&(np.sum((samples-a)*(samples-b),axis=1)<=0)
 z=np.array(signs);return np.all(z>0,axis=0)|np.all(z<0,axis=0),boundary
def assess(poly,tri,other):
 a,ab=winding(poly);r=[triangle(t) for t in tri];c=np.sum([i for i,b in r],axis=0);keep=~(ab|np.any([b for i,b in r]+[triangle(t)[1] for t in other],axis=0));ar=[area(t) for t in tri]
 return dict(n=len(tri),area2=sum(map(abs,ar)),signed2=sum(ar),nonpositive=sum(v<=0 for v in ar),zero=sum(v==0 for v in ar),inside=int(np.sum(keep&a)),gap=int(np.sum(keep&a&(c==0))),overlap=int(np.sum(keep&a&(c>1))),outside=int(np.sum(keep&~a&(c>0))),skipped=int(np.sum(~keep)),sampled=int(np.sum(keep)))
def intersect_area(a,b):
 # exact Sutherland-Hodgman intersection of two positive triangles
 p=[tuple(map(F,q)) for q in a]
 for c,d in zip(b,b[1:]+b[:1]):
  new=[]
  for x,y in zip(p,p[1:]+p[:1]):
   u,v=orient(c,d,x),orient(c,d,y)
   if u>=0:new.append(x)
   if (u>=0)!=(v>=0):
    t=u/(u-v);new.append(tuple(x[i]+t*(y[i]-x[i]) for i in range(2)))
  p=new
  if not p:break
 return abs(area(p)) if p else 0
def verify(r):
 poly=r['p'];e=r['e'];f=r['f'];A=abs(area(poly));assert r['area2']==A and len(e)==len(poly)-2==len(f)
 for key,tri,other in [('ear',e,f),('fan',f,e)]:assert r[key]==assess(poly,tri,other),(r['id'],key,r[key],assess(poly,tri,other))
 # count exact boundary/diagonal incidence, strictly positive triangles, no positive area overlap.
 assert all(area(t)>0 for t in e) and sum(map(area,e))==A
 edge=lambda a,b:tuple(sorted((tuple(a),tuple(b))))
 bound={edge(a,b) for a,b in zip(poly,poly[1:]+poly[:1])};count=collections.Counter(edge(a,b) for t in e for a,b in zip(t,t[1:]+t[:1]))
 assert all(count[x]==1 for x in bound) and all(v==(1 if k in bound else 2) for k,v in count.items())
 assert all(intersect_area(a,b)==0 for a,b in itertools.combinations(e,2))
 return r['fan']['gap']+r['fan']['overlap']+r['fan']['outside']>0
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==40
rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==40
bad=0
for r,c in zip(archive,rows):
 bad+=verify(r)
 assert int(c['polygon_area2'])==r['area2'];assert int(c['id'])==r['id'] and c['type']==r['type']
 for k in ['ear','fan']:
  for key,v in r[k].items():assert int(c[k+'_'+key])==v
# Extra concave and convex nondegenerate integer samples in both directions.
extra=[[[0,0],[30,0],[30,30],[0,30]],[[0,0],[30,0],[30,30],[20,10],[0,30]],[[0,0],[30,0],[29,1]],[[0,0],[30,0],[30,30],[25,30],[25,5],[5,5],[5,30],[0,30]]]
cases=[dict(id=i,type='extra',p=p) for i,p in enumerate(extra+[x[::-1] for x in extra])]
js="const M=require('./core.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(M.measure)))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for r in out:verify(r)
print('40 archived +',len(cases),'extra polygons; exact triangle overlap/edge incidence, 3600 raster positions per method each, all metrics exact; fan abnormal',bad)
