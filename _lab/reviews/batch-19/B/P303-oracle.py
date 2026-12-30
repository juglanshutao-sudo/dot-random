import random,json,subprocess,math,numpy as np
from scipy.signal import convolve,fftconvolve
rng=random.Random(303);cases=[]
for _ in range(120):
 a=[rng.uniform(-100,100) for i in range(rng.randrange(1,40))];b=[rng.uniform(-100,100) for i in range(rng.randrange(1,40))];cases.append([a,b])
cases += [[[1],[2]],[[0]*512,[1]*512],[[1e6]*512,[-1e6,1e6]*256],[[1e6,1e-9,-1e6],[1e6,-1e6]],[[1]*512,[1]*512]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
maxerr=0
for (x,h),r in zip(cases,out):
 n=len(x)+len(h)-1;size=2**math.ceil(math.log2(n));assert r['pad']==size
 ref=convolve(np.array(x,dtype=np.longdouble),np.array(h,dtype=np.longdouble),method='direct')
 norm=max(1,float(np.sum(np.abs(x))*np.max(np.abs(h))))
 d=np.array(r['direct']);ff=np.array(r['fft'])
 assert len(d)==len(ff)==n
 for a in [d,ff]:
  err=float(np.max(np.abs(a-ref)))/norm;maxerr=max(maxerr,err);assert err<1e-12
 assert r['products']==len(x)*len(h) and r['frequencyProducts']==size and r['butterflies']==3*(size//2)*int(math.log2(size))
 assert r['maxError']==max(abs(a-b) for a,b in zip(r['direct'],r['fft'])) and r['imagMax']/norm<1e-12 and r['tailMax']/norm<1e-12
print('PASS 125 independent longdouble direct convolution arrays, padded FFT/operation counts and residue bounds max scaled error',maxerr)
