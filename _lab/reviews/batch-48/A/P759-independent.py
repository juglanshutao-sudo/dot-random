import sys,hashlib,json,subprocess,gzip,math
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.ndimage import convolve1d
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
D=json.loads(raw);assert len(D)==54
fresh=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify([['strokes',60,8,11],['blocks',100,19,17],['strokes',120,30,21],['blocks',0,0,5]].map(v=>m.experiment(...v))))",str((p/'core.js').resolve())]))
N=48;Y,X=np.mgrid[0:N,0:N]
def source(shape,grade,noise):
 fg=np.zeros_like(X,dtype=bool)
 if shape=='strokes':
  for bx in [5,19,33]:
   for by in [6,27]:
    u=X-bx;v=Y-by;box=(u>=0)&(u<10)&(v>=0)&(v<14)
    fg|=box&((u<2)|(v<2)|(v>=12)|((u>=7)&(v<7))|((v>=6)&(v<8)))
 else:fg=((X>=4)&(X<=16)&(Y>=7)&(Y<=21))|((X>=27)&(X<=42)&(Y>=23)&(Y<=40))|((X-32)**2+(Y-10)**2<36)
 seed=759;noisevals=[]
 for _ in range(N*N):
  seed=(seed*1664525+1013904223)&0xffffffff;noisevals.append(noise*(2*seed/2**32-1))
 im=np.clip(np.floor(220-grade*X/47-70*fg+np.array(noisevals).reshape(N,N)+.5),0,255)
 return im,fg
def otsu(im):
 a=sorted(map(int,im.ravel()));n=len(a);total=sum(a);partial=0;best=None;thr=a[0]-1
 for j,x in enumerate(a[:-1],1):
  partial+=x
  if x==a[j]:continue
  # maximize between-cluster variance using exact rational differences of empirical means
  q=Fraction(j*(n-j))*Fraction(partial,j).__sub__(Fraction(total-partial,n-j))**2
  if best is None or q>best:best=q;thr=x
 return thr
def local(im,w):
 K=np.ones(w);S=lambda a:convolve1d(convolve1d(a,K,axis=0,mode='constant'),K,axis=1,mode='constant')
 count=S(np.ones(im.shape));m=S(im)/count;sd=np.sqrt(np.maximum(0,S(im*im)/count-m*m))
 return m*(1+.2*(sd/128-1))
mx=0
for e in D+fresh:
 im,truth=source(e['shape'],e['grade'],e['noise']);assert np.array_equal(im.ravel(),e['image']) and np.array_equal(truth.ravel(),e['truth'])
 t=otsu(im);assert t==e['threshold'];loc=local(im,e['w']);diff=float(np.max(np.abs(loc.ravel()-e['thresholdMap'])));mx=max(mx,diff);assert diff<1e-10
 for name,M in [('global',im<=t),('local',im<=loc)]:
  assert np.array_equal(M.ravel(),e[name])
  tp=int(np.sum(M&truth));fp=int(np.sum(M&~truth));fn=int(np.sum(~M&truth));tn=int(np.sum(~M&~truth));d=e[name+'Metrics']
  assert [d[k] for k in ['tp','fp','fn','tn']]==[tp,fp,fn,tn]
  for k,num,den in [('precision',tp,tp+fp),('recall',tp,tp+fn),('iou',tp,tp+fp+fn),('f1',2*tp,2*tp+fp+fn)]:assert d[k] is None if not den else abs(d[k]-num/den)<1e-12
print(len(D),'archive +',len(fresh),'fresh; exact sorted-prefix Otsu, direct clipped convolution local moments, independent image generation and metrics, max threshold diff',mx)
def compare(rows):
 return (sum(e['localMetrics']['iou']>e['globalMetrics']['iou'] for e in rows),sum(e['localMetrics']['iou']<e['globalMetrics']['iou'] for e in rows),sum(e['localMetrics']['iou']==e['globalMetrics']['iou'] for e in rows))
assert compare(D)==(33,15,6) and compare([e for e in D if e['shape']=='strokes'])==(18,4,5) and compare([e for e in D if e['shape']=='blocks'])==(15,11,1)
for shape,a,b in [('strokes',.398,.994),('blocks',.486,.871)]:
 e=next(e for e in D if e['shape']==shape and e['grade']==140 and e['noise']==12 and e['w']==15)
 assert abs(e['globalMetrics']['iou']-a)<.0005 and abs(e['localMetrics']['iou']-b)<.0005
print('aggregate observations verified: 33 higher, 15 lower, 6 equal IoU, stated scene examples correct')
