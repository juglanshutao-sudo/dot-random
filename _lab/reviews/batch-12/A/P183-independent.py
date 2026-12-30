import sys,json,csv,math,subprocess,itertools
from fractions import Fraction
from pathlib import Path
p=Path(sys.argv[1]).resolve()
def lines(x,y,X,Y):
 dx,dy=X-x,Y-y;ax,ay=abs(dx),abs(dy);n=max(ax,ay)
 if n==0:return [(x,y)],[(x,y)], [[(x,y)]]
 swap=ay>ax;major=(y,x)[not swap];minor=(x,y)[not swap];dm=(dy,dx)[not swap];dn=(dx,dy)[not swap]
 # explicit major/minor pair from coordinate axis
 if swap:major,minor,dm,dn=y,x,dy,dx
 else:major,minor,dm,dn=x,y,dx,dy
 sg=lambda x:1 if x>=0 else -1
 arr=lambda a,b:(b,a) if swap else (a,b)
 bres=[];near=[]
 for i in range(n+1):
  a=major+sg(dm)*i
  rat=Fraction(minor)+Fraction(dn*i,n);f=rat.numerator//rat.denominator;frac=rat-f
  opts=[f,f+1] if frac==Fraction(1,2) else [f+(frac>Fraction(1,2))]
  near.append([arr(a,v) for v in opts])
  bres.append(arr(a,minor+sg(dn)*((2*i*abs(dn)+n)//(2*n))))
 fx,fy=float(x),float(y);sx,sy=dx/n,dy/n;dda=[]
 def jsround(a):f=math.floor(a);return f+(a-f>=.5)
 for _ in range(n+1):
  dda.append((jsround(fx),jsround(fy)));fx+=sx;fy+=sy
 return dda,bres,near
def verify(r):
 args=[r[k] for k in ['x','y','X','Y']];d,b,q=lines(*args);dr,br,_=lines(*args[2:],*args[:2])
 diff=lambda u,v:len(set(u)^set(v))
 expected={'count':len(d),'diff':diff(d,b),'revD':diff(d,dr),'revB':diff(b,br),'ties':sum(len(o)>1 for o in q),'badD':sum(v not in o for v,o in zip(d,q)),'badB':sum(v not in o for v,o in zip(b,q))}
 assert all(r[k]==v for k,v in expected.items()),(args,r,expected)
 for k,a in [('d',d),('b',b),('dr',dr),('br',br),('nearest',q)]:
  if k in r:assert r[k]==json.loads(json.dumps(a)),(args,k,r[k],a)
 return expected
archive=json.loads((p/'evidence/experiment.json').read_text());print(type(archive))
assert len(archive)==6561
rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==len(archive)
counts={k:0 for k in ['diff','revD','revB','ties','badD','badB']}
for r,c in zip(archive,rows):
 vals=verify(r)
 for k,v in counts.items():counts[k]+=bool(vals[k])
 for k,v in c.items():assert int(v)==r[k]
x=[-12,-11,-2,-1,0,1,2,11,12];cases=list(itertools.product(x,repeat=4))
js="const M=require('./core.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.measure(...a,true))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for r in out:verify(r)
print('6561 archive +',len(cases),'signed/edge directed segments; exact Fraction nearest, closed-form integer Bresenham, floating IEEE DDA trace; counts',counts)
