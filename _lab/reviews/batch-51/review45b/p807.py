import pathlib,sys,json,gzip,hashlib,math,subprocess,numpy as np
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0];data=json.loads(raw)
def redistribute(h,L):
 out=np.minimum(h,L);ex=int(h.sum()-out.sum());cap=L-out
 # Find largest whole water-filling level; then spread fractional remainder across remaining eligible bins.
 lo=0
 for k in range(L+1):
  if int(np.minimum(cap,k).sum())<=ex:lo=k
  else:break
 used=np.minimum(cap,lo);out=out+used;remaining=ex-int(used.sum());eligible=np.flatnonzero(out<L)
 if remaining:
  idx=np.floor((np.arange(remaining)+.5)*len(eligible)/remaining).astype(int);out[eligible[idx]]+=1
 assert out.sum()==h.sum() and out.max()<=L
 return out
def compute(a,g,factor):
 a=np.array(a).reshape(48,48);size=48//g;L=math.ceil(factor*size*size/256)
 cum=np.zeros((g,g,256),int);tiles=[]
 for y in range(g):
  for x in range(g):
   h=np.bincount(a[y*size:(y+1)*size,x*size:(x+1)*size].ravel(),minlength=256);red=redistribute(h,L);cum[y,x]=np.cumsum(red);tiles.append((h,red,L))
 D=2*size;den=size*size*D*D
 yy,xx=np.indices(a.shape);jj=(2*xx+1-size)//D;kk=(2*yy+1-size)//D;tx=(2*xx+1-size)%D;ty=(2*yy+1-size)%D
 j0=np.clip(jj,0,g-1);j1=np.clip(jj+1,0,g-1);k0=np.clip(kk,0,g-1);k1=np.clip(kk+1,0,g-1)
 wt=(D-ty)*((D-tx)*cum[k0,j0,a]+tx*cum[k0,j1,a])+ty*((D-tx)*cum[k1,j0,a]+tx*cum[k1,j1,a])
 return ((510*wt+den)//(2*den)).ravel(),tiles
def global_eq(a):
 s=np.sort(a);rank=np.searchsorted(s,a,side='right');return (510*rank+len(a))//(2*len(a))
def verify(e):
 a=np.array(e['image']);clean=np.array(e['clean']);labels=np.array(e['labels']).reshape(48,48)
 c,tiles=compute(a,e['grid'],e['factor']);c0,_=compute(clean,e['grid'],e['factor'])
 G=global_eq(a);G0=global_eq(clean)
 for x,y in [(c,e['clahe']),(c0,e['claheClean']),(G,e['global']),(G0,e['globalClean'])]:assert np.array_equal(x,y)
 for (h,r,L),b in zip(tiles,e['tiles']):
  assert np.array_equal(h,b['hist']) and np.array_equal(r,b['red']) and L==b['limit'] and np.array_equal(np.cumsum(r),b['cum'])
 h=labels[:,1:]!=labels[:,:-1];v=labels[1:,:]!=labels[:-1,:]
 for a,b,key in [(a,clean,'inputMetrics'),(G,G0,'globalMetrics'),(c,c0,'claheMetrics')]:
  z=a.reshape(48,48);edges=np.r_[abs(z[:,1:]-z[:,:-1])[h],abs(z[1:,:]-z[:-1,:])[v]];m=e[key]
  assert np.allclose([m['mean'],m['sd'],m['noiseRMSE']],[a.mean(),a.std(),np.sqrt(np.mean((a-b)**2))],atol=1e-10)
  assert m['edgeN']==len(edges) and (m['edge'] is None if not len(edges) else abs(m['edge']-edges.mean())<1e-10)
for e in data:verify(e)
for sh,noise,g,f in [('shadow',7,3,3),('flat',9,4,5),('bands',3,2,6)]:
 e=json.loads(subprocess.check_output(['node','-e',f'console.log(JSON.stringify(require({json.dumps(str(p/"core.js"))}).experiment("{sh}",{noise},{g},{f})))']));verify(e)
print('archive',len(data),'fresh3 independent water-fill + vectorized integer interpolation PASS',flush=True)
def exercise(page,w):
 page.select_option('#shape',index=1);page.select_option('#noise',index=2);page.select_option('#grid',index=1);page.select_option('#factor',index=1)
 with page.expect_download() as d:page.click('#download')
 e=json.loads(pathlib.Path(d.value.path()).read_bytes());verify(e);return (e['shape'],e['noise'],e['grid'],e['factor'],e['claheMetrics']['noiseRMSE'])
browsers(p,exercise)
