import sys,hashlib,json,gzip,subprocess,math
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
D=json.loads(raw);assert len(D)==54
fresh=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify([['shadow',9,3,3],['flat',2,2,3],['bands',11,4,5]].map(v=>m.experiment(...v))))",str((p/'core.js').resolve())]))
N=48;Y,X=np.mgrid[0:N,0:N]
def source(shape,noise):
 label=np.zeros_like(X) if shape=='flat' else ((X//6+Y//6)%2 if shape=='shadow' else X//8%2)
 base=np.full_like(X,120) if shape=='flat' else (50+140*X/47 if shape=='shadow' else 100+20*Y/47)
 clean=np.floor(base+np.where(label==1,8,-8)+.5).astype(int)
 seed=807;z=[]
 for _ in range(N*N):
  seed=(1664525*seed+1013904223)&0xffffffff;z.append(math.floor(noise*(seed/2**32*2-1)+.5))
 im=np.clip(clean+np.array(z).reshape(N,N),0,255)
 return im,clean,label
def clip(h,L):
 a=np.minimum(h,L);ex=int((h-a).sum());k=0
 # Find largest full water-filling step with remaining cap deficits.
 for q in range(1,L+1):
  if np.minimum(L-a,q).sum()<=ex:k=q
  else:break
 b=np.minimum(a+k,L);rem=ex-int((b-a).sum());eligible=np.flatnonzero(b<L)
 if rem:
  assert rem<len(eligible)
  chosen=eligible[((2*np.arange(rem)+1)*len(eligible))//(2*rem)];b[chosen]+=1
 assert b.sum()==h.sum() and b.max()<=L
 return b
def clahe(im,grid,factor):
 s=N//grid;D=2*s;tiles=[];cum=np.empty((grid,grid,256),dtype=np.int64)
 for r in range(grid):
  for c in range(grid):
   tile=im[r*s:(r+1)*s,c*s:(c+1)*s];h=np.bincount(tile.ravel(),minlength=256);L=math.ceil(factor*s*s/256);d=clip(h,L);cum[r,c]=np.cumsum(d);tiles.append((h,d,L))
 # interpolate separately along x and y from nearest tile center, extend edge values.
 out=np.zeros_like(im)
 for y in range(N):
  by=(2*y+1-s)//D;ty=(2*y+1-s)-by*D;y0,y1=np.clip([by,by+1],0,grid-1)
  for x in range(N):
   bx=(2*x+1-s)//D;tx=(2*x+1-s)-bx*D;x0,x1=np.clip([bx,bx+1],0,grid-1);v=im[y,x]
   A=cum[y0,x0,v]*(D-tx)+cum[y0,x1,v]*tx;B=cum[y1,x0,v]*(D-tx)+cum[y1,x1,v]*tx
   val=A*(D-ty)+B*ty;den=s*s*D*D;out[y,x]=(510*val+den)//(2*den)
 return out,tiles
def geq(im):
 h=np.bincount(im.ravel(),minlength=256);L=(510*np.cumsum(h)+im.size)//(2*im.size);return L[im]
for e in D+fresh:
 im,clean,lab=source(e['shape'],e['noise']);assert all(np.array_equal(a.ravel(),e[k]) for a,k in [(im,'image'),(clean,'clean'),(lab,'labels')])
 G=geq(im);G0=geq(clean);C,tiles=clahe(im,e['grid'],e['factor']);C0,_=clahe(clean,e['grid'],e['factor'])
 for d,(h,red,limit) in zip(e['tiles'],tiles):
  assert np.array_equal(h,d['hist']) and np.array_equal(red,d['red']) and d['limit']==limit
  assert np.array_equal(np.cumsum(red),d['cum']) and np.max(np.abs(255*np.cumsum(red)/red.sum()-np.array(d['lut'])))<1e-12
 for v,k in [(G,'global'),(G0,'globalClean'),(C,'clahe'),(C0,'claheClean')]:assert np.array_equal(v.ravel(),e[k]),(e['shape'],e['noise'],e['grid'],e['factor'],k)
 dx=np.diff(lab,axis=1)!=0;dy=np.diff(lab,axis=0)!=0
 for k,v,cleanOut in [('input',im,clean),('global',G,G0),('clahe',C,C0)]:
  m=e[k+'Metrics'];edges=np.r_[abs(np.diff(v,axis=1))[dx],abs(np.diff(v,axis=0))[dy]]
  assert m['edgeN']==len(edges) and (m['edge'] is None if not len(edges) else abs(m['edge']-edges.mean())<1e-12)
  for a,b in [('mean',v.mean()),('sd',v.std()),('noiseRMSE',np.sqrt(np.mean((v-cleanOut)**2)))]:assert abs(m[a]-b)<1e-10
print(len(D),'archive +',len(fresh),'fresh cases; independent clipped-waterfill redistribution, exact separable LUT interpolation, regenerated inputs and all metrics')
noisy=[e for e in D if e['noise']>0];assert len(noisy)==36
assert all(e['globalMetrics']['noiseRMSE']>e['inputMetrics']['noiseRMSE'] and e['claheMetrics']['noiseRMSE']>e['inputMetrics']['noiseRMSE'] for e in noisy)
assert sum(e['claheMetrics']['noiseRMSE']<e['globalMetrics']['noiseRMSE'] for e in noisy)==20
f=next(e for e in D if e['shape']=='flat' and e['noise']==5 and e['grid']==4 and e['factor']==4);s=next(e for e in D if e['shape']=='shadow' and e['noise']==5 and e['grid']==4 and e['factor']==4)
assert all(abs(f[k+'Metrics']['noiseRMSE']-v)<.000501 for k,v in [('input',2.890),('global',136.440),('clahe',15.415)])
assert all(abs(s[k+'Metrics']['edge']-v)<.000501 for k,v in [('input',16.126),('global',27.726),('clahe',64.207)])
assert s['claheMetrics']['noiseRMSE']>s['globalMetrics']['noiseRMSE']
print('all 36 noisy cases increase response vs input; local lower than global 20/36 and cited counterexamples verified')
