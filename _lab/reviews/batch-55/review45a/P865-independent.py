from pathlib import Path
import sys,hashlib,json,subprocess,random,math,cmath
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def exact(z,r):
 return cmath.exp(-r*r/(1+1j*z))/(1+1j*z)
r=random.Random(865);cases=[dict(z=z,r=u) for z in [-5,-3.4,-1,-1e-12,0,1e-12,1,3.4,5] for u in [0,.15,1.23,4]]+[dict(z=r.uniform(-5,5),r=r.uniform(0,4)) for _ in range(40)]
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))"
D=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cases)]))
for q,d in zip(cases,D):
 z,u=q['z'],q['r'];F=exact(z,u);F0=exact(z,0);w=abs(1+1j*z)
 np.testing.assert_allclose(d['values'],[w,abs(F0)**2,(1/(1+1j*z)).imag*-1,math.degrees(cmath.phase(F0))],atol=1e-11)
 assert abs(d['rows'][0][1]-abs(F)**2)<1e-11 and abs(cmath.exp(1j*d['rows'][1][1])-F/abs(F))<1e-11 and abs(d['rows'][2][1]-1)<1e-12
 x=np.linspace(-4,4,101)
 np.testing.assert_allclose(d['series'][0],[abs(exact(z,a))**2 for a in x],atol=1e-11)
 np.testing.assert_allclose(np.exp(1j*np.array(d['phaseSeries'])),[exact(z,a)/abs(exact(z,a)) for a in x],atol=1e-11)
print(len(cases),'fresh analytic complex field samples and 101-point intensity/wrapped phase; sign symmetry and waist/near-zero')
def FFT(z,L,N):
 x=np.arange(-N//2,N//2)*(2*L/N);k=np.fft.fftfreq(N,d=2*L/N)*2*np.pi;R2=x[:,None]**2+x[None,:]**2;f=np.exp(-R2)
 U=np.fft.ifft2(np.fft.fft2(f)*np.exp(-1j*z*(k[:,None]**2+k[None,:]**2)/4));ref=np.exp(-R2/(1+1j*z))/(1+1j*z)
 E=np.max(abs(U-ref));ratio=np.sum(abs(U)**2)/np.sum(abs(f)**2)
 return E,ratio,U,ref,x
for z in [-5,-1.4,0,2.3,5]:
 E,P,U,T,x=FFT(z,20,256);assert E<1e-6 and abs(P-1)<1e-12
 bad=FFT(z,3,64)[0]
 if z!=0:assert bad>E
 print('FFT z',z,'window20 complex max',E,'window3 error',bad)
import csv
from scipy.fft import fft2,ifft2,fftfreq
refs=list(csv.DictReader(open(p/'evidence/reference.csv')));assert len(refs)==72
for e in refs:
 z,L,N=float(e['z']),float(e['half_box']),int(e['N']);dx=2*L/N;xx=(np.arange(N)-N//2)*dx;k=2*np.pi*fftfreq(N,dx);R2=xx[:,None]**2+xx[None,:]**2;K2=k[:,None]**2+k[None,:]**2
 f=np.exp(-R2);F=ifft2(fft2(f)*np.exp(-1j*z*K2/4));T=np.exp(-R2/(1+1j*z))/(1+1j*z);center=R2<=4
 E=np.max(abs(F[center]-T[center]));power=np.sum(abs(F)**2)*dx**2;p0=np.sum(f*f)*dx**2;phase=np.angle(F[N//2,N//2])
 assert abs(E-float(e['central_max_complex_abs_error']))<1e-11 and abs(power-float(e['power']))<1e-11 and abs(p0-float(e['initial_power']))<1e-11 and abs(phase-float(e['center_phase']))<1e-11
print('72 archived FFT fields independently recomputed with SciPy backend, central complex error/power/phase, wrap counterexample')
