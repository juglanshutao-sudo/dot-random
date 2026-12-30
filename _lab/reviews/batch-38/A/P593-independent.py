from common import *
import numpy as np,math
from scipy.integrate import quad
def ref(mode,a,p,N):
 # Compute integrals as integrable weighted quadrature, independent direct/transformed sums long-double pairwise.
 a=np.longdouble(a);t=(np.arange(N,dtype=np.longdouble)+.5)/N
 x=t**p
 if mode=='sqrt':
  f=lambda x:(1+a*x)/np.sqrt(x)
  exact=quad(lambda z:1+float(a)*z,0,1,weight='alg',wvar=(-.5,0),epsabs=1e-12)[0]
 else:
  f=lambda x:(1+a*x)*np.log(x)
  exact=quad(lambda z:1+float(a)*z,0,1,weight='alg-loga',wvar=(0,0),epsabs=1e-12)[0]
 d=np.sum(f(t),dtype=np.longdouble)/N
 v=np.sum(f(x)*(p*t**(p-1)),dtype=np.longdouble)/N
 return exact,float(d),float(v)
def check(r):
 vals=ref(*(r[k] for k in ['mode','a','p','N']))
 got=np.array([r['exact'],r['dir'],r['tr']]);assert np.max(abs(got-vals))<1e-13
 d,t=abs(vals[1]-vals[0]),abs(vals[2]-vals[0]);assert abs(r['errD']-d)<1e-13 and abs(r['errT']-t)<1e-13
 return np.max(abs(got-vals))
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='7aa259950964ede86b94298adc198a549b10263fb1223b185806c2bebe90ebd6'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==60 and raw==candidate(p,'console.log(JSON.stringify(require("./model").experiment()))')
 rng=random.Random(593);cases=[[rng.choice(['sqrt','log']),rng.uniform(0,3),rng.choice([2,4]),rng.choice([16,64,256,1024,4096])] for _ in range(36)]
 got=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>M.calc(...x))))')
 errs=[check(r) for r in raw+got];print('PASS 60 archived +36 new cases, weighted QUADPACK exact and long-double unsimplified Jacobian sums, max abs difference',max(errs),'function sample pairs',sum(r['N'] for r in raw+got))
