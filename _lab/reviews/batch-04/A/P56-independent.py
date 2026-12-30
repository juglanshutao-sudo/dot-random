from pathlib import Path
import json,sys,subprocess,math
import numpy as np
p=Path(sys.argv[1]).resolve()
rng=np.random.default_rng(846)
cases=[([[0,0],[50,0],[100,0],[150,0]],.37),([[4,1],[4,1],[4,1],[4,1]],.5)]
for _ in range(100):cases.append(((rng.random((4,2))*[600,340]).tolist(),float(rng.uniform(.002,.998))))
js="""const M=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([p,t])=>[M.point(p,t),M.derivatives(p,t),M.split(p,t),M.length(p)])));"""
out=json.loads(subprocess.check_output(['node','-e',js,str(p/'core.js')],input=json.dumps(cases),text=True))
def value(a,t):
 s=1-t
 return s**3*a[0]+3*s*s*t*a[1]+3*s*t*t*a[2]+t**3*a[3]
maxerr=0
for (a,t),(v,d,sp,L) in zip(cases,out):
 a=np.array(a);sp=np.array(sp);s=1-t
 f=value(a,t);d1=3*(s*s*(a[1]-a[0])+2*s*t*(a[2]-a[1])+t*t*(a[3]-a[2]))
 d2=6*(s*(a[2]-2*a[1]+a[0])+t*(a[3]-2*a[2]+a[1]))
 speed=np.linalg.norm(d1);k=None if speed<1e-9 else (d1[0]*d2[1]-d1[1]*d2[0])/speed**3
 assert np.allclose(f,v,atol=1e-10) and np.allclose(d1,d['d'],atol=1e-10) and np.allclose(d2,d['dd'],atol=1e-10)
 assert abs(speed-d['speed'])<1e-9
 assert d['curvature'] is None if k is None else abs(k-d['curvature'])<1e-9*max(1.,abs(k))
 for u in np.linspace(0,1,101):
  e=max(np.linalg.norm(value(a,u*t)-value(sp[:4],u)),np.linalg.norm(value(a,t+u*(1-t))-value(sp[3:],u)))
  maxerr=max(maxerr,e);assert e<1e-9
 samples=np.array([value(a,u) for u in np.linspace(0,1,257)])
 assert abs(np.linalg.norm(np.diff(samples,axis=0),axis=1).sum()-L)<1e-8
print('Independent Bernstein polynomial/differentiation oracle: 102 cubic curves, 20604 split reparameterization point pairs; max geometric error',maxerr,'; derivative, curvature and stated256-chord length agree')
