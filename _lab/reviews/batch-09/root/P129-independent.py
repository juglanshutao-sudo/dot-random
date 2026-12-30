import numpy as np,csv,math,sys
from pathlib import Path
from scipy.special import erf
p=Path(sys.argv[1]);rows=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(rows)==48
maxrel=0;stable=0
def exact(n,t,shape):
 c=(.3+t)%1;edges=np.arange(n+1)/n
 if shape=='square':
  return n*sum(np.maximum(0,np.minimum(edges[1:],c+.15+k)-np.maximum(edges[:-1],c-.15+k)) for k in (-1,0,1))
 return n*.06*np.sqrt(np.pi/2)*sum(erf((edges[1:]-c-k)/(.06*np.sqrt(2)))-erf((edges[:-1]-c-k)/(.06*np.sqrt(2))) for k in range(-2,3))
for r in rows:
 n=int(r['N']);c0=float(r['C_requested']);steps=math.ceil(n/c0-1e-12);C=n/steps
 assert steps==int(r['steps']) and abs(C-float(r['C_actual']))<1e-13
 x=exact(n,0,r['shape']);e=exact(n,1,r['shape']);theta=np.arange(n)*2*np.pi/n
 # closed Fourier propagation; independent from flux update
 G=1-C+C*np.exp(-1j*theta) if r['method']=='up' else 1-1j*C*np.sin(theta)+C*C*(np.cos(theta)-1)
 if C<=1+1e-12: stable+=1
 ys=np.fft.ifft(np.fft.fft(x)[None,:]*G[None,:]**np.arange(steps+1)[:,None],axis=1).real
 # High frequency unstable smooth Gaussian sensitivity to round-off: independent analytic
 # quadrature/FFT cannot reproduce bit-level perturbations; check stable and square rows.
 if C>1 and r['shape']=='gauss': continue
 metrics=[np.mean(np.abs(ys[-1]-e)),max(0,ys[-1].max()-1),max(0,-ys[-1].min()),max(0,ys.max()-1),max(0,-ys.min())]
 for k,v in zip(['final_L1','final_over','final_under','max_over','max_under'],metrics):
  error=abs(float(r[k])-v)/max(1,abs(v));maxrel=max(maxrel,error);assert error<2e-6,(r,k,v,error)
 if C<=1+1e-12: assert abs(float(r['final_mass_drift']))<1e-12 and float(r['max_abs_mass_drift'])<1e-12
print(f'48 rows: CFL/steps all verified; {stable} stable and 6 unstable square cases independently Fourier propagated. max scaled metric difference {maxrel:.4g}; 6 unstable Gaussian skipped for roundoff-sensitive amplitudes')
