from common import *
import numpy as np,math,cmath
from scipy.signal import fftconvolve
def ref(mode,tau,w,N):
 comps=[(6,1)] if mode==1 else [(3,1),(3,tau)]
 exact=2+sum(d/(1+1j*w*t) for d,t in comps)
 burn=math.ceil(12*max(t for _,t in comps)/(2*math.pi/w));L=(burn+1)*N
 phase=np.arange(L)*2*math.pi/N; h=2*math.pi/(w*N)
 forcing=np.cos(phase+math.pi/N);y=2*np.cos(phase)
 # Exact convolution quadrature over each piecewise held interval; causal one-sample delay.
 for delta,t in comps:
  kernel=delta*(-np.expm1(-h/t))*np.exp(-np.arange(L)*h/t)
  v=fftconvolve(forcing,kernel)[:L-1];y[1:]+=v
 last=y[-N:];proj=np.fft.rfft(last)[1]*2/N
 return exact,burn,last,proj
def check(d):
 e,b,s,q=ref(*(d[k] for k in ('mode','tau','w','N')))
 err=max(abs(s-np.array(d['samples'])[:,1]));assert err<2e-10
 assert b==d['burn'] and abs(e-complex(d['exact']['re'],-d['exact']['loss']))<1e-12 and abs(q-complex(d['re'],-d['loss']))<2e-10
 assert abs(abs(e-q)-d['error'])<2e-10
 return err,abs(e-q)
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='261cd025914c7416d3d23671f504ba1105bd39d9574d937e40a1e01ce1b14778'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==54
 rng=random.Random(545);cases=[[rng.choice([1,2]),rng.uniform(.2,3),rng.uniform(.2,10),rng.choice([16,64,256])] for _ in range(24)]
 out=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>M.run(...x))))')
 live=candidate(p,'console.log(JSON.stringify(require("./model").experiment()))');assert raw==live
 errs=[check(d)[0] for d in raw+out];print('PASS',len(raw),len(out),'FFT convolution cases',sum(d['N'] for d in raw+out),'last-period samples, max err',max(errs))
