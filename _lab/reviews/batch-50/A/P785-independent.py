import sys,hashlib,json,subprocess,math,itertools
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def oracle(sx,sy,a,t,L,n):
 dx=2*L/n;X=np.arange(n)*dx-L;k=2*np.pi*np.fft.fftfreq(n,dx)
 # Separable direct DFTs from normalized one-dimensional heat masses, not authored two-dimensional FFT.
 F=np.exp(-2j*np.pi*np.arange(n)[:,None]*np.arange(n)/n);phase=np.exp(-a*t*k*k)
 def periodic(s):
  h=np.exp(-X*X/(2*s*s));h/=h.sum()*dx
  return (F.conj().T@(phase*(F@h))/n).real
 U=np.outer(periodic(sy),periodic(sx));wx=math.sqrt(sx*sx+2*a*t);wy=math.sqrt(sy*sy+2*a*t)
 v=lambda w:np.exp(-X*X/(2*w*w))/(math.sqrt(2*math.pi)*w)
 A=np.outer(v(wy),v(wx));err=np.sum(abs(U-A))*dx*dx
 return U,A,[wx,wy,U.sum()*dx*dx,err]
cases=[dict(sx=sx,sy=sy,a=a,t=t,L=L,n=n) for (sx,sy,a,t,L),n in itertools.product([(.5,.5,.1,0,4),(.5,2,2,5,4),(.8,1.5,.8,2,6),(1.73,.63,.32,3.3,9),(2,2,2,5,12),(2,.5,.1,0,12)], [32,64,128])]
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))",str((p/'model.js').resolve()),json.dumps(cases)]));mx=0
for c,z in zip(cases,out):
 U,A,v=oracle(*[c[k] for k in ['sx','sy','a','t','L','n']]);n=c['n'];dx=2*c['L']/n
 assert np.max(np.abs(np.array(z['values'])-v))<1e-10
 for f,ref in [('field',U),('analytic',A)]:
  d=np.max(abs(np.array(z[f])-ref));mx=max(mx,d);assert d<1e-11
 for vals,ref in zip(z['series'],[A,U]):
  expected=np.r_[ref[n//2],ref[n//2,0]];assert np.max(np.abs(np.array(vals)-expected))<1e-11
 assert abs(z['rows'][0][1]-A.sum()*dx*dx)<1e-11 and abs(z['rows'][1][1]-U.min())<1e-11 and z['rows'][2][1]<1e-11
print(len(cases),'fresh every field cell/central profile via separable direct DFT + analytic outer Gaussian product; max absolute field difference',mx)
import csv
archive=list(csv.DictReader((p/'evidence/reference.csv').open()))
for d in archive:
 U,A,v=oracle(float(d['sx']),float(d['sy']),float(d['alpha']),float(d['time']),float(d['L']),int(d['N']))
 assert abs(v[2]-float(d['total_heat']))<1e-10 and abs(v[3]-float(d['analytic_L1_sample']))<1e-10
print(len(archive),'archived heat mass and finite/infinite L1 records independently reproduced')
