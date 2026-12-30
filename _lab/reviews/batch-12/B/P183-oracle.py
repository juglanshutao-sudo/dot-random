from fractions import Fraction
import math,json,csv,subprocess,itertools
from pathlib import Path
def nearest(x,y,X,Y):
 dx,dy=X-x,Y-y;n=max(abs(dx),abs(dy))
 if not n:return [[(x,y)]]
 axis=abs(dy)>abs(dx);major0=y if axis else x;majorD=dy if axis else dx;minor0=x if axis else y;minorD=dx if axis else dy
 out=[]
 for i in range(n+1):
  m=major0+(1 if majorD>0 else -1)*i;q=Fraction(minor0)+Fraction(minorD*i,n);lo=q.numerator//q.denominator
  z=q-lo;mn=[lo,lo+1]if z==Fraction(1,2)else[lo+(z>Fraction(1,2))]
  out.append([(u,m)if axis else(m,u)for u in mn])
 return out
def bres(x,y,X,Y):
 # Integer raster closed form: exact nearest major-axis projection; at ties choose toward endpoint.
 q=nearest(x,y,X,Y);axis=abs(Y-y)>abs(X-x);sign=(X-x if axis else Y-y)
 return [a[-1]if sign>0 else a[0]for a in q]
def dda(x,y,X,Y):
 dx,dy=X-x,Y-y;n=max(abs(dx),abs(dy))
 if not n:return [(x,y)]
 dx/=n;dy/=n;a=[]
 for i in range(n+1):
  # JS Math.round nearest integer, ties toward +infinity without extra rounded addition.
  a.append((math.floor(x)+(x-math.floor(x)>=.5),math.floor(y)+(y-math.floor(y)>=.5)));x+=dx;y+=dy
 return a
def measure(x,y,X,Y):
 d=dda(x,y,X,Y);b=bres(x,y,X,Y);dr=dda(X,Y,x,y);br=bres(X,Y,x,y);q=nearest(x,y,X,Y)
 diff=lambda a,b:len(set(a)^set(b))
 return dict(x=x,y=y,X=X,Y=Y,count=len(d),diff=diff(d,b),revD=diff(d,dr),revB=diff(b,br),ties=sum(len(a)>1 for a in q),badD=sum(v not in a for v,a in zip(d,q)),badB=sum(v not in a for v,a in zip(b,q)))
p=Path('evidence/experiment.csv')
if p.exists():rows=[{k:int(v)for k,v in r.items()}for r in csv.DictReader(p.open())]
else:rows=json.loads(Path('evidence/experiment.json').read_text())['rows']
assert len(rows)==6561
for r in rows:assert r==measure(*(r[k]for k in ['x','y','X','Y'])),(r,measure(*(r[k]for k in ['x','y','X','Y'])))
# Additional negative coordinate / all directions generated; full arrays compare to model.
cases=list(itertools.product(range(-3,4),repeat=4))
js="""const M=require('./core');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(x=>M.measure(...x,true))))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for x,r in zip(cases,o):
 expected=measure(*x);assert {k:r[k]for k in expected}==expected
 assert r['d']==[list(z)for z in dda(*x)]and r['b']==[list(z)for z in bres(*x)]and r['nearest']==[[list(z)for z in a]for a in nearest(*x)]
print(len(rows),'exhaustive raw grids +',len(cases),'negative/positive octants complete traces, exact Fraction nearest and endpoint-direction tie Bresenham, IEEE float DDA')
