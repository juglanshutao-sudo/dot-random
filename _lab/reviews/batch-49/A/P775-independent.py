import sys,hashlib,json,subprocess,gzip,math
from pathlib import Path
import numpy as np
from scipy.ndimage import maximum_filter,minimum_filter
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
D=json.loads(raw);assert len(D)==54
fresh=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify([['step',.09,1.5,.08],['box',.12,1.2,.27],['stripes',.07,2.4,.19],['step',0,.8,.5]].map(v=>m.experiment(...v))))",str((p/'core.js').resolve())]))
N=33;Y,X=np.mgrid[0:N,0:N]
def source(shape,noise):
 if shape=='step':v=np.where(X<16,.25,.75)
 elif shape=='box':v=np.where((X>=9)&(X<=23)&(Y>=8)&(Y<=24),.75,.25)
 else:v=.5+.18*np.where((X//3)%2,1,-1)
 s=775;z=[]
 for _ in range(N*N):s=(1664525*s+1013904223)&0xffffffff;z.append(noise*(2*s/2**32-1))
 return v,np.clip(v+np.array(z).reshape(N,N),0,1)
def filt(im,space,ran):
 r=math.ceil(3*space);pad=np.pad(im,r);mask=np.pad(np.ones_like(im),r)
 win=np.lib.stride_tricks.sliding_window_view(pad,(2*r+1,2*r+1));valid=np.lib.stride_tricks.sliding_window_view(mask,(2*r+1,2*r+1));a=np.arange(-r,r+1);K=np.exp(-(a[:,None]**2+a[None,:]**2)/(2*space**2))
 G=K*valid;B=G*np.exp(-(win-im[:,:,None,None])**2/(2*ran**2))
 return np.sum(win*G,axis=(-1,-2))/np.sum(G,axis=(-1,-2)),np.sum(win*B,axis=(-1,-2))/np.sum(B,axis=(-1,-2))
mx=0
for e in D+fresh:
 truth,im=source(e['shape'],e['noise']);assert np.max(np.abs(truth.ravel()-e['clean']))<1e-12 and np.max(np.abs(im.ravel()-e['image']))<1e-12
 G,B=filt(im,e['sigma'],e['range']);flat=maximum_filter(truth,size=3,mode='nearest')==minimum_filter(truth,size=3,mode='nearest');dx=np.diff(truth,axis=1);dy=np.diff(truth,axis=0);edx=dx!=0;edy=dy!=0
 for name,z in [('input',im),('gaussian',G),('bilateral',B)]:
  if name!='input':
   d=float(np.max(np.abs(z.ravel()-e[name])));mx=max(mx,d);assert d<1e-12
  m=e[name+'Metrics'];err=(z-truth)**2
  edge=np.r_[np.abs(np.diff(z,axis=1))[edx],np.abs(np.diff(z,axis=0))[edy]]
  assert m['flatN']==int(flat.sum()) and m['edgeN']==len(edge)
  assert abs(m['rmse']-np.sqrt(err.mean()))<1e-12 and abs(m['flatRmse']-np.sqrt(err[flat].mean()))<1e-12 and abs(m['edgeContrast']-edge.mean())<1e-12 and abs(m['trueContrast']-np.r_[abs(dx[edx]),abs(dy[edy])].mean())<1e-12
print(len(D),'archive +',len(fresh),'fresh; independent vectorized clipped windows, seeded source recreation and all metrics, max filter output diff',mx)
better=sum(e['bilateralMetrics']['rmse']<e['gaussianMetrics']['rmse'] for e in D);worse=sum(e['bilateralMetrics']['rmse']>e['gaussianMetrics']['rmse'] for e in D);assert (better,worse)==(50,4)
for ran,G,Be in [(.04,(.05944,.09985),(.07738,.50865)),(.12,(.05944,.09985),(.03857,.50092)),(.35,(.05944,.09985),(.03186,.31139))]:
 e=next(x for x in D if x['shape']=='step' and x['noise']==.15 and x['sigma']==2 and x['range']==ran)
 for key,t in [('gaussianMetrics',G),('bilateralMetrics',Be)]:assert max(abs(e[key]['rmse']-t[0]),abs(e[key]['edgeContrast']-t[1]))<.0000051
print('aggregate 50 better/4 worse RMSE and all three cited step examples independently verified')
