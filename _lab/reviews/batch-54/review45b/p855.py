import pathlib,sys,json,subprocess,gzip,hashlib,math,random,numpy as np
from common import freeze,browsers
from oracles54 import seam_brute
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2])
def energy(a):
 x=np.pad(a,((0,0),(1,1)),mode='edge');y=np.pad(a,((1,1),(0,0)),mode='edge')
 return abs(x[:,:-2]-x[:,2:])+abs(y[:-2,:]-y[2:,:])
def shortest(e):
 # independent Bellman shortest distance vector for each next row, no source path tie assumption
 d=e[-1].astype(float)
 for row in e[-2::-1]:
  x=np.pad(d,(1,1),constant_values=np.inf);d=row+np.minimum(np.minimum(x[:-2],x[1:-1]),x[2:])
 return d.min()
def audit(d):
 a=np.array(d['img'],dtype=int);m=np.array(d['mask'],dtype=int);orig=a.copy();mask=m.copy();h,w=a.shape
 assert h==d['h'] and w==d['w']
 seed=d['seed']
 for y in range(h):
  for x in range(w):
   center=w/2+d['shift']+(math.floor(5*math.sin(y/6)+.5) if d['type']==2 else 0)
   target=abs(x-center)<8 and 5<=y<h-5
   v=(220 if target else 45) if d['type']==0 else ((124 if target else (40 if (x+y)%2 else 220)) if d['type']==1 else (180 if target else (105 if x%5==0 else 65)))
   seed=(1664525*seed+1013904223)%2**32;v=max(0,min(255,v+math.floor(d['noise']*(2*seed/2**32-1)+.5)))
   assert m[y,x]==int(target) and a[y,x]==v
 assert len(d['carve']['history'])==d['k']
 for j,r in enumerate(d['carve']['history']):
  xs=np.array(r['path']);assert len(xs)==h and np.min(xs)>=0 and np.max(xs)<a.shape[1] and np.max(abs(np.diff(xs)))<=1
  e=energy(a);assert e[np.arange(h),xs].sum()==r['cost']==shortest(e)
  keep=np.arange(a.shape[1])[None,:]!=xs[:,None];a=a[keep].reshape(h,-1);m=m[keep].reshape(h,-1)
 assert np.array_equal(a,d['carve']['img']) and np.array_equal(m,d['carve']['mask'])
 k=d['k'];w2=w-k;cols=np.floor((np.arange(w2)+.5)*w/w2).astype(int)
 assert np.array_equal(orig[:,cols],d['resize']['img']) and np.array_equal(mask[:,cols],d['resize']['mask'])
 for i,m2 in enumerate([m,mask[:,cols]]):
  q=d['metrics'][i];assert math.isclose(np.mean(abs(mask.sum(1)-m2.sum(1))),q['widthMAE'],abs_tol=1e-10) and math.isclose(m2.sum()/mask.sum(),q['areaRatio'],abs_tol=1e-10)
 return np.sign(d['metrics'][0]['widthMAE']-d['metrics'][1]['widthMAE'])
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
arch=json.loads(raw);stats=[audit(d) for d in arch];print('archive',len(arch),'seam better/worse/tie',stats.count(-1),stats.count(1),stats.count(0),flush=True)
rng=random.Random(855);tiny=[[[rng.randrange(0,15) for _ in range(rng.randrange(2,7))]for _ in range(1)] for k in range(1)]
tiny=[]
for _ in range(54):
 w,h=rng.randrange(2,7),rng.randrange(2,7);tiny.append([[rng.randrange(0,15) for _ in range(w)] for _ in range(h)])
fresh=[[t,rng.uniform(-2,2),rng.uniform(0,24),rng.randrange(2**32),rng.randrange(19,28),rng.randrange(14,24),rng.randrange(1,8)]for t in range(3)for _ in range(6)]
payload=[tiny,fresh]
code=f'''const C=require({json.dumps(str(p/"core.js"))});let [e,f]=JSON.parse(require("fs").readFileSync(0));console.log(JSON.stringify([e.map(C.seam),f.map(x=>{{let k=x.pop(),d=C.data(...x),a=C.carve(d.img,d.mask,k),b=C.resize(d.img,d.mask,k);return {{...d,k,carve:a,resize:b,metrics:[C.metric(d.mask,a.mask),C.metric(d.mask,b.mask)]}}}})]))'''
a,b=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(payload).encode()))
for e,r in zip(tiny,a):
 best,paths=seam_brute(e);assert r['cost']==best and r['path'] in paths
for d in b:audit(d)
print('54 fresh exhaustive tiny seams + 18 fresh full carve/resize cases PASS',flush=True)
def exercise(page,w):
 for t,s,e,k in [(0,-3,0,16),(1,-3,12,24),(2,2,12,8)]:
  for id,val in [('type',t),('shift',s),('noise',e),('k',k)]:page.select_option('#'+id,value=str(val))
  with page.expect_download() as d:page.click('#export')
  q=json.loads(d.value.path().read_text());assert [q[z] for z in ['type','shift','noise','k']]==[t,s,e,k];audit(q)
  for id,target in [('carved',q['carve']['img']),('scaled',q['resize']['img'])]:
   page.locator('#mask').set_checked(False)
   pix=page.locator('#'+id).evaluate("e=>Array.from(e.getContext('2d').getImageData(0,0,e.width,e.height).data)")
   a=np.array(pix).reshape(q['h'],q['w']-k,4)
   assert np.array_equal(a[:,:,0],target) and np.array_equal(a[:,:,1],target) and np.array_equal(a[:,:,2],target) and (a[:,:,3]==255).all()
  page.locator('#mask').set_checked(True)
 return '3 real exports + live grayscale canvas pixel arrays'
if '--oracle-only' not in sys.argv:browsers(p,exercise)
