import numpy as np,json,gzip,hashlib
from scipy.ndimage import median_filter,uniform_filter
from pathlib import Path
raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw.sha256').read_text().split()[0]
R=json.loads(raw);assert len(R)==48
wins=loss=ties=0;dmax=0
for d in R:
 y,x=np.indices((16,16));kind=d['kind'];s=d['seed']
 P=np.full_like(x,128) if kind=='flat' else np.where(x<8,35,220) if kind=='step' else np.where((x==7)|(y==8),235,45) if kind=='line' else 30+6*(x+y)
 assert P.ravel().tolist()==d['clean'];A=P.copy();mask=[]
 for i in range(256):
  s=(1664525*s+1013904223)%2**32;u=s/2**32
  s=(1664525*s+1013904223)%2**32
  if u<d['rate']:mask.append(i);A.flat[i]=255 if s>=2**31 else 0
 assert mask==d['mask'] and A.ravel().tolist()==d['noisy']
 mse={}
 for k,a in [('noisy',A),('median',median_filter(A,3,mode='nearest')),('mean',uniform_filter(A.astype(float),3,mode='nearest'))]:
  delta=np.max(abs(a.ravel()-np.array(d[k])));dmax=max(delta,dmax);assert delta<1e-10
  errs=[]
  for axis in [0,1]:
   diff=np.diff(P,axis=axis);err=np.diff(a,axis=axis)-diff;errs.extend((err[abs(diff)>=40]**2).tolist())
  res=d['metrics'][k]; mse[k]=np.mean((P-a)**2)
  assert abs(res['mse']-mse[k])<1e-9 and len(errs)==res['edgePairs']
  assert abs(res['edgeMSE']-np.mean(errs))<1e-9 if errs else res['edgeMSE'] is None
 wins+=mse['median']<mse['mean']-1e-10;loss+=mse['median']>mse['mean']+1e-10;ties+=abs(mse['median']-mse['mean'])<=1e-10
print('PASS all 48 sources/noise masks, 24576 filtered pixels SciPy oracle edge MSE; max pixel delta',dmax,'wins/loss/ties',wins,loss,ties)
