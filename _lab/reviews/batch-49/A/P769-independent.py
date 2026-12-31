import sys,hashlib,json,subprocess,math,itertools
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def oracle(s,t,L,n):
 dx=2*L/n;x=np.arange(n)*dx-L;psi=np.exp(-x*x/(4*s*s));psi/=np.sqrt(np.sum(psi*psi)*dx)
 freq=2*np.pi*np.fft.fftfreq(n,dx);phase=np.exp(-.5j*freq*freq*t)
 if n==64:
  F=np.exp(-2j*np.pi*np.arange(n)[:,None]*np.arange(n)/n);v=F.conj().T@(phase*(F@psi))/n
 else:v=np.fft.ifft(phase*np.fft.fft(psi))
 rho=np.abs(v)**2;st=math.sqrt(s*s+t*t/(4*s*s));ana=np.exp(-.5*x*x/(st*st))/(math.sqrt(2*math.pi)*st)
 mass=np.sum(rho)*dx;rms=np.sqrt(np.dot(rho,x*x)*dx/mass);err=np.sum(np.abs(rho-ana))*dx
 return rho,ana,[st,rms,mass,err],[np.sum(ana)*dx,rho[0],rho.max(),dx]
cases=[dict(s=s,t=t,L=L,n=n) for (s,t,L),n in itertools.product([(.5,0,5),(.5,6,5),(.71,2.7,9),(1,2,10),(2,0,16),(2,6,16),(1.3,4.4,6)], [64,128,256,512])]
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))",str((p/'model.js').resolve()),json.dumps(cases)]));mx=0
for c,z in zip(cases,out):
 rho,ana,vals,rows=oracle(c['s'],c['t'],c['L'],c['n'])
 assert np.max(np.abs(np.array(z['values'])-vals))<1e-11 and np.max(np.abs(np.array([r[1] for r in z['rows']])-rows))<1e-11
 d=np.max(np.abs(np.array(z['density'])-rho));mx=max(mx,d);assert d<1e-11
 for x,ref in zip(z['series'],[ana,rho]):
  assert np.max(np.abs(np.array(x)-np.r_[ref,ref[0]]))<1e-11
 assert abs(vals[2]-1)<1e-12
print(len(cases),'fresh packet cases with every density point via independent direct DFT (64) / NumPy FFT, finite periodic RMS/error/mass and analytic width. max density diff',mx)
import csv
archive=list(csv.DictReader((p/'evidence/reference.csv').open()))
for d in archive:
 s,t,L,n=float(d['sigma']),float(d['time']),float(d['L']),int(d['N']);rho,ana,v,r=oracle(s,t,L,n)
 assert abs(v[0]-float(d['analytic_sigma']))<1e-11 and abs(v[1]-float(d['periodic_rms']))<1e-11 and abs(v[3]-float(d['analytic_L1_sample']))<1e-11
print(len(archive),'archived finite-periodic and analytic comparison records reproduced')
