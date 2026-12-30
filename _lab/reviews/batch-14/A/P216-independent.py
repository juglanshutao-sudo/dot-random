import sys,json,subprocess,itertools,math
from pathlib import Path
import mpmath as mp
p=Path(sys.argv[1]).resolve();mp.mp.dps=65
def oracle(e,d,y):
 e,d,y=map(mp.mpf,(e,d,y))
 if e==1:return [float((d*d-y*y)/(2*d))]
 # independent standard centered conic form
 a=1-e*e;mid=-e*e*d/a
 rad=(e*d/a)**2-y*y/a
 if rad<0 and abs(rad)<mp.mpf('1e-9'):rad=0
 if rad<0:raise ValueError(rad)
 dx=mp.sqrt(rad)
 return sorted(map(float,(mid+dx,mid-dx)))
cases=[]
for e,d,z in itertools.product([.25,.5,.99,1,1.01,1.5,2],[1,2,4],[4,8,100]):
 ym=min(z,e*d/math.sqrt(1-e*e)) if e<1 else z
 for f in [-.99,-.5,0,.5,.99]:cases.append([e,d,ym*f])
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.points(...a).map(p=>[p,M.metrics(p,a[0],a[1])]))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)));mx=0.;mr=0.
for (e,d,y),a in zip(cases,out):
 got=sorted(x[0][0] for x in a);want=oracle(e,d,y);assert len(got)==len(want)
 for x,z in zip(got,want):mx=max(mx,abs(x-z));assert abs(x-z)<1e-9*max(1,abs(z))
 for ((x,Y),r) in a:
  assert Y==y;res=math.hypot(x,y)-e*abs(x-d);mr=max(mr,abs(res));assert abs(res)<1e-10*max(1,abs(x));assert abs(r['ratio']-e)<1e-10
print(len(cases),'configurations high-precision centered conic oracle; max x delta',mx,'distance residual',mr)
