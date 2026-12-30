import sys,json,subprocess,itertools,math
from pathlib import Path
import mpmath as mp
p=Path(sys.argv[1]);mp.mp.dps=70
cases=[[d,r,t] for d,r,t in itertools.product([.5,4,10],[.2,.99,1,1.01,5,1-1e-12,1+1e-12],[0,.01,math.pi/2,math.pi,2*math.pi])]
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>[M.locus(a[0],a[1]),M.point(...a)])))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)));mx=0.
for (d,r,t),(l,xy) in zip(cases,out):
 D,R,T=map(mp.mpf,(d,r,t))
 if r==1:
  assert l=={'type':'line','x':0};x=mp.mpf(0);y=D*mp.sin(T)
 else:
  # Independent squared-distance expansion: (1-r²)(x²+y²+d²/4)+d(1+r²)x=0.
  mid=D*(R*R+1)/(2*(R*R-1));radius=D*R/abs(R*R-1)
  x=mid-mp.sign(R-1)*radius*mp.cos(T);y=radius*mp.sin(T)
  assert l['type']=='circle' and abs(mp.mpf(l['center'])-mid)<abs(mid)*mp.mpf('1e-12') and abs(mp.mpf(l['radius'])-radius)<radius*mp.mpf('1e-12')
 for z,v in zip(xy,[x,y]):
  e=abs(float(v)-z)/max(1,abs(float(v)));mx=max(mx,e);assert e<1e-12
 a,b=map(mp.mpf,xy);ratio=mp.sqrt((a+D/2)**2+b*b)/mp.sqrt((a-D/2)**2+b*b);assert abs(ratio-R)<mp.mpf('1e-12')
print(len(cases),'high precision distance ratio/center/radius near k=1, max normalized coordinate delta',mx)
