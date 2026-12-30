from common import *
import numpy as np,math,mpmath as mp
def ref(rad):
 with mp.workdps(70):
  a,b,c=map(lambda x:mp.mpf(str(x)),rad); k=[1/a,1/b,1/c];ss=sum(k);det=2*mp.sqrt(k[0]*k[1]+k[1]*k[2]+k[2]*k[0])
  roots=[ss+det,ss-det]
  # angle via law of cosines; center in standard plane.
  L=a+b;phi=mp.acos((L*L+(a+c)**2-(b+c)**2)/(2*L*(a+c)));cen=[[mp.mpf(0),mp.mpf(0)],[L,mp.mpf(0)],[(a+c)*mp.cos(phi),(a+c)*mp.sin(phi)]]
  return [float(k) for k in roots],np.array(cen,float)
def check(rad,r):
 K,cen=ref(rad);bases=r['base'];assert np.allclose(cen,[[v['x'],v['y']] for v in bases],rtol=1e-12,atol=1e-12)
 for i,j in [(0,1),(0,2),(1,2)]:assert abs(np.linalg.norm(cen[i]-cen[j])-rad[i]-rad[j])<1e-12
 err=0
 for k,v in zip(K,r['sol']):
  assert math.isclose(k,v['k'],abs_tol=2e-13,rel_tol=1e-11)
  if v['line']:
   assert abs(k)<1e-8
   n=np.array(v['n']);assert abs(np.linalg.norm(n)-1)<1e-7
   delta=max(abs(cen@n+v['d']-rad));assert delta<1e-7
  else:
   t=v['signed'];assert math.isclose(t,1/k,rel_tol=1e-7)
   p=np.array([v['x'],v['y']]);rr=np.linalg.norm(cen-p,axis=1)
   # positive: external radius sum; negative enclosing: internal difference.
   expect=np.abs(np.array(rad)+t);delta=np.max(abs(rr-expect)/np.maximum(1,expect));assert delta<1e-8
  err=max(err,delta)
 return err
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='dc3f2433d66814fae417c7f8efb84f837fa936fb3623f0a390c436a942336f4c'
 rng=random.Random(584);cases=[[1,1,1],[1,1,.25],[1,1,.1],[.1,.1,.1],[5,5,5],[.1,5,5],[1,1,.2500000001],[1,1,.2499999999],[1,1,.25001],[1,1,.24999]]
 cases += [[rng.uniform(.1,5) for _ in range(3)] for _ in range(220)]
 got=candidate(p,'const S=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(S.solve)))')
 print('PASS',len(cases),'cases independent 70-digit curvature roots and tangency/line distances, max residual metric',max(check(a,r) for a,r in zip(cases,got)))
