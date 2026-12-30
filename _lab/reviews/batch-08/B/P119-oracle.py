import json,csv,math
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt
rows=json.loads(Path('evidence/experiment.json').read_text())['rows']
pixels=list(csv.DictReader(Path('evidence/pixels.csv').open()))
assert len(rows)==36 and len(pixels)==20736
def mask(seed,k):
 def rng(s):
  while True:
   s=(1664525*s+1013904223)%2**32;yield s/2**32
 r=rng(seed);Y,X=np.indices((24,24));a=np.zeros((24,24),bool)
 if k==0:
  for _ in range(7):a.flat[int(next(r)*576)]=True
 elif k==1:
  cx=5+12*next(r);cy=5+12*next(r);rad=2+4*next(r);a=(X-cx)**2+(Y-cy)**2<=rad**2
 else:
  x=2+int(next(r)*7);y=2+int(next(r)*6);a=((X>=x)&(X<x+4)&(Y>=y)&(Y<y+13))|((X>=x)&(X<x+12)&(Y>=y+10)&(Y<y+13))
 return a
maxerr=0;better=0;under=[0,0]
for i,row in enumerate(rows):
 a=mask(row['seed'],row['kind']);Y,X=np.indices(a.shape);sy,sx=np.where(a)
 exact=distance_transform_edt(~a)
 dx=np.abs(X[:,:,None]-sx);dy=np.abs(Y[:,:,None]-sy);mn=np.minimum(dx,dy);mx=np.maximum(dx,dy)
 c34=np.min(mx+(4/3-1)*mn,axis=-1);octile=np.min(mx+(math.sqrt(2)-1)*mn,axis=-1)
 b=~a
 assert row['sources']==a.sum()and row['sampleN']==b.sum()and row['exactChecks']==576*a.sum()
 # Total undirected adjacent relations = horizontal + vertical + two diagonal sets. Each checked twice.
 assert row['chamferChecks']==2*(2*24*23+2*23*23)
 for suffix,c in [('34',c34),('Oct',octile)]:
  e=(c-exact)[b];D=dict(mae=np.mean(abs(e)),rmse=np.sqrt(np.mean(e**2)),max=max(abs(e)),min=min(0,min(e)),over=sum(e>1e-9),under=sum(e< -1e-9),equal=sum(abs(e)<=1e-9))
  for key,v in D.items():
   err=abs(row[key+suffix]-v);maxerr=max(err,maxerr);assert err<1e-9,(row,key,v)
  under[0 if suffix=='34'else 1]+=D['under']
 better+=row['mae34']<row['maeOct']-1e-9
 for j,p in enumerate(pixels[i*576:(i+1)*576]):
  assert [int(p[k])for k in ['seed','kind','x','y','source']]==[row['seed'],row['kind'],j%24,j//24,int(a.flat[j])]
  for k,v in [('exact',exact.flat[j]),('c34',c34.flat[j]),('octile',octile.flat[j])]:
   err=abs(float(p[k])-v);maxerr=max(err,maxerr);assert err<1e-10
print(len(rows),'all stats and',len(pixels),'pixel records vs SciPy EDT & direct metric min; max abs',maxerr,'3/4 better',better,'undercounts',under)
