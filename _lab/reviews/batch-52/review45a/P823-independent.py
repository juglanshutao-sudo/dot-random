from pathlib import Path
import sys,hashlib,gzip,json,subprocess
import numpy as np
from scipy.ndimage import correlate1d,correlate
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def blur(a):
 k=np.array([1,4,6,4,1])/16
 return correlate1d(correlate1d(a,k,axis=0,mode='nearest'),k,axis=1,mode='nearest')
def oracle(e):
 n=e['n'];i=np.asarray(e['ideal'],dtype=float).reshape(n,n);c=blur(i);seed=e['seed'];noise=[]
 for _ in range(n*n):
  seed=(seed*1664525+1013904223)%2**32;noise.append((seed/2**32*2-1)*e['noise'])
 a=c+np.reshape(noise,(n,n));u=a+e['gain']*(a-blur(a));l=a+e['gain']*(a-correlate(a,np.array([[0,.25,0],[.25,0,.25],[0,.25,0]]),mode='nearest'))
 for x,k in zip([c,a,u,l],['clean','input','u','l']):np.testing.assert_allclose(x.flatten(),e[k],atol=1e-10)
 flat=np.abs(i-c)<1e-9
 for x,m in zip([a,u,l],e['metrics']):
  assert abs(np.mean((x-i)**2)-m['mse'])<1e-9 and abs(np.sqrt(np.mean((x[flat]-i[flat])**2))-m['rms'])<1e-9 and np.sum((x<0)|(x>255))==m['clip']
 return e['metrics']
if __name__=='__main__':
 raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
 D=json.loads(raw);assert len(D)==54
 for d in D:
  m=oracle(d)
  if d['type']==2 and d['noise']>0:assert m[0]['mse']<min(m[1]['mse'],m[2]['mse'])
 print('54 archived arrays recomputed via separable SciPy 1D and cross convolution, 12 noise-over-sharpen counterexamples')
 # fresh periodic checkerboard interior differentiates the frequency gains and DC preservation
 js="let m=require(process.argv[1]);let a=JSON.parse(process.argv[2]);console.log(JSON.stringify(['unsharp','lap'].map(k=>m.sharp(a,12,k,1.7))))"
 for a in [np.full((12,12),42.),np.fromfunction(lambda y,x:100+20*(-1.)**(x+y),(12,12)),np.fromfunction(lambda y,x:100+20*(-1.)**x,(12,12))]:
  u,l=map(lambda x:np.reshape(x,(12,12)),json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(a.flatten().tolist())])))
  np.testing.assert_allclose(u,a+1.7*(a-blur(a)),atol=1e-11);np.testing.assert_allclose(l,a+1.7*(a-correlate(a,np.array([[0,.25,0],[.25,0,.25],[0,.25,0]]),mode='nearest')),atol=1e-11)
 print('three fresh fields (DC, checkerboard, axis alternating), 864 output pixels')
