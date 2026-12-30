from common import *
from fractions import Fraction as F
import math,numpy as np
def ref(x,m):
 x=list(map(lambda v:F(str(v)),x));a,b,c,d=map(lambda v:F(str(v)),m);det=a*d-b*c
 cr=lambda q:(q[0]-q[2])*(q[1]-q[3])/((q[0]-q[3])*(q[1]-q[2]))
 h=[(a*v+b,c*v+d) for v in x];r=cr(x);ys=[None if abs(v)<F('1e-8') else u/v for u,v in h]
 return dict(det=det,h=h,y=ys,original=r,homogeneous=r,affine=None if None in ys else cr(ys),pole=None if not c else -d/c)
def check(x,m,r):
 e=ref(x,m);err=0
 for k in ['det','original','homogeneous','affine','pole']:
  if e[k] is None:assert r[k] is None
  else:
   error=abs(float(e[k])-r[k]);err=max(err,error);assert math.isclose(float(e[k]),r[k],abs_tol=1e-10,rel_tol=1e-9)
 assert np.allclose(np.array(e['h'],float),r['h'],atol=1e-12,rtol=1e-12)
 for a,b in zip(e['y'],r['y']):
  if a is None:assert b is None
  else:assert math.isclose(float(a),b,abs_tol=1e-10,rel_tol=1e-9)
 return err
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='baf6a4f27099655eedb2a0f626d7f1120592e33ff4da137d12bf406ab15145f3'
 rng=random.Random(568);cases=[]
 for _ in range(350):
  x=[v/10 for v in rng.sample(range(-100,101),4)]
  while True:
   a,b,c,d=[rng.randint(-50,50)/10 for _ in range(4)]
   if abs(a*d-b*c)>.05:break
  cases.append([x,[a,b,c,d]])
 cases += [[[-2,0,1,3],[0,1,1,0]],[[1,3,-1,4],[-1,0,0,1]],[[5,1,3,4],[1,2,0,1]],[[0,1,2,3],[0,1,1,1e-9]]]
 out=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([x,m])=>M.run(x,m))))')
 err=max(check(x,m,r) for (x,m),r in zip(cases,out));bad=[[[0,0,1,2],[1,0,0,1]],[[0,1,2,3],[1,2,2,4]],[[0,1e-7,2,3],[1,0,0,1]],[[0,1,2,11],[1,0,0,1]]]
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(bad)+'.map(([x,m])=>{try{M.run(x,m);return false}catch(e){return true}})))');assert all(got)
 print('PASS',len(cases),'exact rational Möbius mappings/cross-ratio + four invalid cases, max absolute scalar diff',err)
