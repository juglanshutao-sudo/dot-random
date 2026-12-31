import pathlib,sys,json,gzip,hashlib,math,collections,subprocess,random,numpy as np
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2])
D=math.pi/180
def audit(d):
 n=d['n'];m=(n-1)/2;theta=d['theta'];rho=d['rho'];seed=d['seed'];cs=math.cos(theta*D);sn=math.sin(theta*D)
 img=np.array(d['img']).reshape(n,n)
 # independent regenerated LCG grayscale pixels
 for y,x in np.ndindex(n,n):
  dist=(x-m)*cs+(y-m)*sn-rho;v=30+190*min(1,max(0,(dist+1)/2));seed=(1664525*seed+1013904223)%2**32
  assert img[y,x]==math.floor(max(0,min(255,v+d['noise']*(2*seed/2**32-1)))+.5)
 # independent edge extraction and angular differences from scalar atan2
 es=[]
 for y in range(1,n-1):
  for x in range(1,n-1):
   dx=int(img[y,x+1])-int(img[y,x-1]);dy=int(img[y+1,x])-int(img[y-1,x])
   if dx*dx+dy*dy>=45**2:es.append((x-m,y-m,dx,dy,(math.atan2(dy,dx)/D+360)%180))
 assert len(es)==len(d['es'])
 for a,b in zip(es,d['es']):
  assert tuple(b[k]for k in ['x','y','gx','gy'])==a[:4] and abs(a[-1]-b['angle'])<1e-10
 R=math.ceil(math.sqrt(2)*m)+1
 for i,(mode,tol) in enumerate([('full',180),('guided',d['tolerance'])]):
  A=np.zeros((36,2*R+1),dtype=int)
  for x,y,dx,dy,angle in es:
   for t in range(36):
    dt=abs(angle-5*t);diff=min(dt,180-dt)
    if diff<=tol:
     j=math.floor(x*math.cos(5*t*D)+y*math.sin(5*t*D)+.5)+R;A[t,j]+=1
  got=d[mode];assert got['R']==R and got['count']==int(A.sum()) and np.array_equal(A,got['A']),(theta,mode,d['seed'],d['noise'])
  if A.max()==0:assert got['peak'] is None and d['metrics'][i] is None;continue
  t,j=np.unravel_index(A.argmax(),A.shape);peak=got['peak'];assert peak==dict(theta=int(5*t),rho=int(j-R),votes=int(A.max()))
  normal=np.array([cs,sn]);perp=np.array([-sn,cs]);fit=np.array([math.cos(5*t*D),math.sin(5*t*D)])
  e=np.mean(abs(np.stack([rho*normal+k*perp for k in [-10,0,10]])@fit-peak['rho']))
  angle=min(abs(theta-5*t),180-abs(theta-5*t))
  assert abs(e-d['metrics'][i]['lineMAE'])<1e-10 and abs(angle-d['metrics'][i]['angle'])<1e-10
 return 0 if d['metrics'][1] is None else np.sign(d['metrics'][1]['lineMAE']-d['metrics'][0]['lineMAE']) if abs(d['metrics'][1]['lineMAE']-d['metrics'][0]['lineMAE'])>1e-8 else 0
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
archive=json.loads(raw);stat=[audit(d)for d in archive];print('archive',len(archive),'guided better/worse/tie',stat.count(-1),stat.count(1),stat.count(0),flush=True)
rng=random.Random(871);cases=[[rng.uniform(0,179.99),rng.uniform(0,60),rng.randrange(2**32),rng.randrange(16,38),rng.uniform(.1,20)]for _ in range(20)]
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"core.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(([a,b,c,d,e])=>m.compare(m.data(a,b,c,d),e))))'],input=json.dumps(cases).encode()))
for d in v:audit(d)
print('fresh',len(v),'off-grid angle/noise/size/seed/window cases PASS',flush=True)
def exercise(page,w):
 for vals in [(45,60,77,2),(23,20,5,12),(157,0,77,12)]:
  for id,val in zip(['theta','noise','seed','tol'],vals):page.select_option('#'+id,value=str(val))
  with page.expect_download() as x:page.click('#export')
  d=json.loads(x.value.path().read_text());assert tuple(d[k]for k in ['theta','noise','seed','tolerance'])==vals;audit(d)
  for id,k in [('fheat','full'),('gheat','guided')]:
   pixels=page.locator('#'+id).evaluate("e=>Array.from(e.getContext('2d').getImageData(0,0,e.width,e.height).data)")
   A=np.array(d[k]['A']).T;a=np.array(pixels).reshape(A.shape[0],A.shape[1],4)
   peak=d[k]['peak'];v=np.floor(255*A/(peak['votes'] if peak else 1)+.5)
   expect=np.stack([np.floor(v*.4+.5),v,v,np.full_like(v,255)],axis=-1)
   if peak:expect[peak['rho']+d[k]['R'],peak['theta']//5]=[255,92,65,255]
   assert np.array_equal(a,expect)
 return 'three live export arrays and complete heatmap pixel buffers'
if '--oracle-only' not in sys.argv:browsers(p,exercise)
