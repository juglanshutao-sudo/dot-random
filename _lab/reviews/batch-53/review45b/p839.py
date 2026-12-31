import pathlib,sys,subprocess,json,gzip,hashlib,math,itertools,random
import numpy as np
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2])
def verify(d,verify_seed=True):
 n=d['n'];a=np.array(d['raw']).reshape(n,n);truth=np.array(d['truth'],dtype=float).reshape(n,n,3);ref=np.zeros((n,n,3));edge=np.zeros_like(ref)
 # explicitly identify the RGGB lattice and valid neighboring offsets
 def cf(y,x):return [0,1,1,2][2*(y&1)+(x&1)]
 if verify_seed:
  seed=d['seed']
  for y,x in itertools.product(range(n),repeat=2):
   seed=(1664525*seed+1013904223)%2**32
   v=truth[y,x,cf(y,x)]+d['noise']*(2*seed/2**32-1)
   assert abs(a[y,x]-max(0,min(255,v)))<1e-10
 for y,x in itertools.product(range(n),repeat=2):
  for c in range(3):
   if c==cf(y,x):ref[y,x,c]=a[y,x];continue
   av=[a[j,k] for j,k in itertools.product(range(max(0,y-1),min(y+2,n)),range(max(0,x-1),min(x+2,n))) if cf(j,k)==c]
   ref[y,x,c]=math.fsum(av)/len(av)
  edge[y,x]=ref[y,x]
  if cf(y,x)!=1 and 0<y<n-1 and 0<x<n-1:
   l,r,u,v=a[y,x-1],a[y,x+1],a[y-1,x],a[y+1,x]
   best=min([abs(l-r),abs(u-v)])
   if abs(l-r)==best and abs(u-v)!=best:edge[y,x,1]=(l+r)/2
   elif abs(u-v)==best and abs(l-r)!=best:edge[y,x,1]=(u+v)/2
 for i,(k,ex) in enumerate([('linear',ref),('edge',edge)]):
  got=np.array(d[k]).reshape(n,n,3);assert np.max(abs(got-ex))<1e-10,(k,d['type'])
  dif=got-truth;rgb=np.mean(dif**2);ch=(np.mean((dif[:,:,0]-dif[:,:,1])**2)+np.mean((dif[:,:,2]-dif[:,:,1])**2))/2
  assert abs(rgb-d['metrics'][i]['mse'])<1e-8 and abs(ch-d['metrics'][i]['chroma'])<1e-8
 return np.sign(d['metrics'][1]['mse']-d['metrics'][0]['mse']) if abs(d['metrics'][1]['mse']-d['metrics'][0]['mse'])>1e-8 else 0
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
arch=json.loads(raw);stats=[verify(d) for d in arch];print('archive',len(arch),'edge better/worse/tie',stats.count(-1),stats.count(1),stats.count(0),flush=True)
rng=random.Random(839);cases=[[t,rng.randrange(2),rng.uniform(0,50),rng.randrange(2**32),rng.randrange(5,19)]for t in range(5)for _ in range(5)]
out=json.loads(subprocess.check_output(['node','-e',f'const C=require({json.dumps(str(p/"core.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(x=>{{let d=C.data(...x),linear=C.recon(d.raw,d.n,"linear"),edge=C.recon(d.raw,d.n,"edge");return {{...d,linear,edge,metrics:[C.metrics(d.truth,linear),C.metrics(d.truth,edge)]}}}})))'],input=json.dumps(cases).encode()))
for d in out:verify(d)
print('fresh off-grid 25 cases PASS',flush=True)
def exercise(page,w):
 for t,h,n,s in [(2,1,24,88),(3,0,8,17),(4,1,0,88)]:
  for k,v in [('type',t),('phase',h),('noise',n),('seed',s)]:page.select_option('#'+k,value=str(v))
  with page.expect_download() as x:page.click('#export')
  d=json.loads(x.value.path().read_text());assert [d[k] for k in ['type','phase','noise','seed']]==[t,h,n,s];verify(d)
  for k in ['truth','linear','edge','raw']:
   pixels=page.locator('#'+k).evaluate("e=>Array.from(e.getContext('2d').getImageData(0,0,e.width,e.height).data)")
   a=np.array(pixels).reshape(32,32,4);assert (a[:,:,3]==255).all()
   if k!='raw':assert np.array_equal(a[:,:,:3],np.floor(np.array(d[k]).reshape(32,32,3)+.5))
  assert 'RGB MSE' in page.locator('#metrics').inner_text()
 return 'three independent live exports + canvas pixel buffers'
if "--oracle-only" not in sys.argv:browsers(p,exercise)
