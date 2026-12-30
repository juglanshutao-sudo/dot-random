import json,math,numpy as np
from pathlib import Path
def solve(mode,tau,w,N):
 ps=[(6,1)]if mode==1 else [(3,1),(3,tau)]
 theta=2*np.pi/N;h=theta/w;burn=math.ceil(12*max(t for _,t in ps)/(2*np.pi/w))
 ns=np.arange(burn*N,(burn+1)*N);phase=theta*np.arange(N)
 samples=2*np.cos(phase);exact=2+0j
 # Forced finite recurrence solved via complex geometric series from zero initial state.
 for D,t in ps:
  a=np.exp(-h/t);B=(1-a)*D*np.exp(.5j*theta)/(np.exp(1j*theta)-a)
  samples += np.real(B*(np.exp(1j*theta*ns)-a**ns))
  exact+=D/(1+1j*w*t)
 z=2/N*np.sum(samples*np.exp(-1j*phase))
 return burn,samples,exact,z
if __name__=='__main__':
 r=json.load(open('evidence/experiment.json'));err=[]
 for a in r:
  b,y,E,z=solve(*(a[k]for k in ['mode','tau','w','N']))
  assert b==a['burn'] and np.allclose(y,np.array(a['samples'])[:,1],atol=2e-11,rtol=1e-11)
  assert np.allclose([E.real,-E.imag,z.real,-z.imag],[a['exact']['re'],a['exact']['loss'],a['re'],a['loss']],atol=2e-11)
  assert abs(abs(E-z)-a['error'])<2e-11
  err.append(abs(E-z))
 print('PASS',len(r),'archived finite transients from closed-form geometric convolution, every sample and complex demodulation; max discretization discrepancy',max(err))
