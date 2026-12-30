import numpy as np,math,json
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text())['rows']
assert len(rows)==32
def shape(k,seed):
 def gen(s):
  while True:
   s=(s*1664525+1013904223)%2**32;yield s/2**32
 r=gen(seed);cx=15+2*next(r);cy=15+2*next(r);t=np.pi*next(r);w=11+9*next(r);h=3+8*next(r)
 p=[[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]]if k==0 else[[-w/2,-h/2],[w/2,-h/2],[(next(r)-.5)*w,h/2]]
 return np.array(p)@np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])+[cx,cy]
def areas(p):
 # Independent exact integral of polygon's horizontal slice within each pixel:
 # break at polygon vertices and crossings of integer x boundaries, then width linear on each interval.
 edges=list(zip(p,np.roll(p,-1,axis=0)))
 A=np.zeros((32,32))
 for y in range(32):
  for x in range(32):
   br=[y,y+1]+[v[1] for v in p if y<v[1]<y+1]
   for a,b in edges:
    if a[0]!=b[0]:
     for bx in (x,x+1):
      q=(bx-a[0])/(b[0]-a[0]);by=a[1]+q*(b[1]-a[1])
      if 0<q<1 and y<by<y+1:br.append(by)
   br=sorted(set(br))
   for yl,yh in zip(br,br[1:]):
    mid=(yl+yh)/2
    E=[(a,b)for a,b in edges if min(a[1],b[1])<mid<max(a[1],b[1])]
    if len(E)!=2:continue
    def width(yy):
     l,h=sorted(a[0]+(yy-a[1])*(b[0]-a[0])/(b[1]-a[1])for a,b in E)
     return max(0,min(x+1,h)-max(x,l))
    A[y,x]+=(yh-yl)*(width(yl)+width(yh))/2
 return A
def sample(p,k):
 # Independent NumPy winding halfspaces at grid centers (also for k64).
 # Only bounding box local cells; no scanline/count threshold logic.
 out=np.zeros((32,32))
 left=max(0,int(np.floor(p[:,0].min())));right=min(32,int(np.ceil(p[:,0].max())))
 lo=max(0,int(np.floor(p[:,1].min())));hi=min(32,int(np.ceil(p[:,1].max())))
 X=(np.arange(left*k,right*k)+.5)/k;Y=(np.arange(lo*k,hi*k)+.5)/k
 ok=np.ones((len(Y),len(X)),bool)
 for a,b in zip(p,np.roll(p,-1,axis=0)):
  ok &= (b[0]-a[0])*(Y[:,None]-a[1])-(b[1]-a[1])*(X[None,:]-a[0])>=-1e-12
 out[lo:hi,left:right]=ok.reshape(hi-lo,k,right-left,k).mean(axis=(1,3))
 return out
m=0;edgewins=[0]*3
for r in rows:
 p=shape(r['kind'],r['seed']);ref=areas(p);mask=(ref>1e-9)&(ref<1-1e-9);assert mask.sum()==r['edgeN']
 for k in [1,4,8,64]:
  s=sample(p,k);d=np.abs(s-ref)
  checks={'ref64mae':d.mean()}if k==64 else {f'mae{k}':d.mean(),f'edge{k}':d[mask].mean(),f'area{k}':abs(s.sum()-ref.sum())}
  for a,v in checks.items():
   delta=abs(v-r[a]);m=max(delta,m);assert delta<1e-9,(r,a,v,delta)
 edgewins[0]+=r['edge4']<r['edge1']-1e-12;edgewins[1]+=r['edge8']<r['edge1']-1e-12;edgewins[2]+=r['edge8']<r['edge4']-1e-12
print(len(rows),'raw rows; max abs difference',m,'edge improvements',edgewins)
