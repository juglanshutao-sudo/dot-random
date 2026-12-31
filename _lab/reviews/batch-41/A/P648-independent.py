from common import *
import mpmath as mp,math
def ref(k):
 with mp.workdps(80):
  n=6*2**k;lo=n*mp.sin(mp.pi/n);hi=n*mp.tan(mp.pi/n)
  assert lo<mp.pi<hi
  return n,float(lo),float(hi),float(hi-lo)
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='9f1a0b3f6b08ce963f18cdbad870720d7df581f6e467baaf173dfaef2929ba62';got=candidate(p,'const M=require("./core");console.log(JSON.stringify(M.bounds(10)))');assert len(got)==11;errs=[]
 for k,r in enumerate(got):
  n,a,b,g=ref(k);assert r['n']==n and r['lo']<math.pi<r['hi']
  errs.extend([abs(r['lo']-a),abs(r['hi']-b),abs(r['gap']-g)]);assert max(errs)<1e-12
  if k:assert r['gap']<got[k-1]['gap'] and r['lo']>got[k-1]['lo'] and r['hi']<got[k-1]['hi']
 print('PASS 11 high-precision inscribed/circumscribed trigonometric bounds, strict monotonicity and pi bracket; max abs',max(errs))
