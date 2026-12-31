from pathlib import Path
import sys,hashlib,gzip,json,subprocess
import numpy as np
from scipy.signal import convolve2d
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def masks(n):
 Y,X=np.indices((n,n));return np.stack([(Y%2==0)&(X%2==0),(Y%2)!=(X%2),(Y%2==1)&(X%2==1)],axis=-1)
def recon(a,n):
 a=np.array(a).reshape(n,n);M=masks(n);planes=[]
 for c in range(3):
  # Edge-normalized interpolation from forward convolution, not source per-pixel loops.
  den=convolve2d(M[:,:,c].astype(float),np.ones((3,3)),mode='same');num=convolve2d(a*M[:,:,c],np.ones((3,3)),mode='same')
  planes.append(np.where(M[:,:,c],a,num/den))
 lin=np.stack(planes,axis=-1);edge=lin.copy()
 L,R,U,D=a[1:-1,:-2],a[1:-1,2:],a[:-2,1:-1],a[2:,1:-1];H,V=np.abs(L-R),np.abs(U-D);g=edge[1:-1,1:-1,1];miss=~M[1:-1,1:-1,1]
 g[miss&(H<V)]=((L+R)/2)[miss&(H<V)];g[miss&(H>V)]=((U+D)/2)[miss&(H>V)]
 return lin,edge
def audit(e):
 n=e['n'];seed=e['seed'];Y,X=np.indices((n,n));phase=e['phase'];t=e['type']
 if t<3:
  mask=X+phase>=n/2 if t==0 else (X+Y+phase)>=n if t==1 else (X+phase)%2==0
  high,low=(230,25) if t==2 else (210,35);T=np.repeat(np.where(mask,high,low)[:,:,None],3,axis=-1)
 elif t==3:T=np.where(((X+Y+phase)%6<3)[:,:,None],[220,30,60],[25,180,225])
 else:T=np.stack([40+4*X,70+3*Y,np.full((n,n),130)],axis=-1)
 M=masks(n);raw=[]
 for v in T[M]:
  seed=(seed*1664525+1013904223)&0xffffffff;raw.append(min(255,max(0,v+e['noise']*(seed/2**32*2-1))))
 np.testing.assert_array_equal(T.reshape(-1,3),e['truth']);np.testing.assert_allclose(raw,e['raw'],atol=1e-11)
 lin,edge=recon(raw,n)
 for k,a,m in [('linear',lin,e['metrics'][0]),('edge',edge,e['metrics'][1])]:
  np.testing.assert_allclose(a.reshape(-1,3),e[k],atol=1e-11);assert np.allclose(a[M],raw)
  d=a-T;ch=d[:,:,[0,2]]-d[:,:,1,None]
  assert abs(np.mean(d**2)-m['mse'])<1e-9 and abs(np.mean(ch**2)-m['chroma'])<1e-9
 return e['metrics'][0]['mse']-e['metrics'][1]['mse']
if __name__=='__main__':
 raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0];D=json.loads(raw);assert len(D)==60
 v=[audit(e) for e in D];print('60 archived synthetic raw images + both algorithms/true RGB/metrics, better/worse/tie:',sum(x>1e-9 for x in v),sum(x<-1e-9 for x in v),sum(abs(x)<=1e-9 for x in v))
 rng=np.random.default_rng(873)
 js="let m=require(process.argv[1]);let q=JSON.parse(process.argv[2]);console.log(JSON.stringify(['linear','edge'].map(v=>m.recon(q.a,q.n,v))))"
 for n in [2,3,5,8,13]:
  a=rng.uniform(0,255,n*n);expected=recon(a,n);out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(dict(n=n,a=a.tolist()))]))
  for z,x in zip(out,expected):np.testing.assert_allclose(z,x.reshape(-1,3),atol=1e-11)
 print('5 new odd/even tiny matrices with independent mask-normalized edges including minimal n=2')
