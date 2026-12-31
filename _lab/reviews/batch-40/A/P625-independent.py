from common import *
import numpy as np,math
from decimal import Decimal as D,localcontext
def ref(Pe,N):
 with localcontext() as ctx:
  ctx.prec=80;p=D(str(Pe))/N;xs=np.arange(N+1)/N
  if not p:return xs,xs,xs
  def sol(q):
   if not q:return np.r_[np.zeros(N),1.]
   # Inverse characteristic root, bounded in modulus; avoids unstable high powers.
   den=1-q**N
   return np.array([float((q**(N-i)-q**N)/den) for i in range(N+1)])
  # central inverse characteristic (2-p)/(2+p), upwind 1/(1+p)
  ce=sol((2-p)/(2+p));up=sol(1/(1+p));z=D(str(Pe));ex=np.array([float(((z*D(i)/N).exp()-1)/(z.exp()-1)) for i in range(N+1)])
 return ce,up,ex
def check(a):
 ce,up,ex=ref(a['Pe'],a['N']);e=max(np.max(abs(ce-a['ce'])),np.max(abs(up-a['up'])),np.max(abs(ex-a['ex'])));assert e<1e-10
 for vals,k in [(ce,'C'),(up,'U')]:
  assert abs(a['err'+k]-np.max(abs(vals-ex)))<1e-10 and a['non'+k]==bool(np.any(np.diff(vals)<-1e-10))
  assert np.allclose(a['bounds'+k],[vals.min(),vals.max()],atol=1e-10)
 return e
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='4ceb5b091a66cf42a6426f483d362aca8806931844eed972f0ad303255d1bc53';raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==30 and raw==candidate(p,'console.log(JSON.stringify(require("./model").experiment()))')
 rng=random.Random(625);cases=[]
 for n in [8,16,32,64,128,256]:
  cases.extend([[rng.uniform(0,100),n] for _ in range(6)])
 for n in [8,16,32]:
  for d in [-1e-10,0,1e-10]:cases.append([2*n+d,n])
 cases += [[1e-9,256],[100,8],[0,256]]
 got=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>M.calc(...x))))')
 e=[check(r) for r in raw+got];print('PASS 30 archived+',len(got),'extra, independent 80-digit characteristic roots and continuous exp,',sum(3*(r['N']+1) for r in raw+got),'node values max abs difference',max(e))
