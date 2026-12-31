import sys,hashlib,json,subprocess,gzip,math
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
data=json.loads(raw);assert len(data)==48
fresh=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify([['blob2',1.3,1.2],['blob35',3.3,1.25],['edge',2.7,1.15],['flat',2.2,1.3]].map(v=>m.experiment(...v))))",str((p/'core.js').resolve())]))
def field(shape):
 y,x=np.mgrid[-16:17,-16:17]
 if shape=='flat':return np.full((33,33),.4)
 if shape=='edge':return (x>=0).astype(float)
 s=2 if shape=='blob2' else 3.5
 return np.exp(-(x*x+y*y)/(2*s*s))
def symbol(s):
 r=int(math.ceil(4*s));k=np.arange(-r,r+1)
 w=np.exp(-.5*(k/s)**2);w/=w.sum()
 # Center second derivative by the weighted second moment, independent algebra.
 D=w*(k*k-np.dot(w,k*k))/s**4
 G=np.zeros(33);L=np.zeros(33)
 for i,a,b in zip(k,w,D):G[i%33]+=a;L[i%33]+=b
 return np.fft.fft(G),np.fft.fft(L)
maxerr=0
for e in data+fresh:
 s,k=e['sigma'],e['k'];I=field(e['shape']);assert np.max(np.abs(I.ravel()-e['image']))<1e-12
 F=np.fft.fft2(I);G,L=symbol(s);G2,_=symbol(k*s)
 log=np.fft.ifft2(F*s*s*(np.outer(G,L)+np.outer(L,G))).real
 dog=np.fft.ifft2(F*(np.outer(G2,G2)-np.outer(G,G))/(k-1)).real
 E=dog-log
 for name,a in [('log',log),('dog',dog),('err',E)]:
  d=float(np.max(np.abs(a.ravel()-e[name])));maxerr=max(maxerr,d);assert d<1e-11
 assert abs(np.sqrt(np.mean(E**2))-e['rmse'])<1e-12 and abs(np.max(abs(E))-e['maxError'])<1e-12
 assert abs(log[16,16]-e['centerLog'])<1e-12 and abs(dog[16,16]-e['centerDog'])<1e-12
 if e['shape']=='flat':assert np.max(abs(log))<1e-12 and np.max(abs(dog))<1e-12
 if e['shape'].startswith('blob'):
  r0=2 if e['shape']=='blob2' else 3.5
  continuum=-2*s*s*r0*r0/(s*s+r0*r0)**2
  assert abs(log[16,16]-continuum)<.003
print('48 archive +4 fresh settings,',52*1089*3,'values via independent folded periodic FFT, metrics and continuum blob center. max absolute diff',maxerr)
