from pathlib import Path
import os,sys,json,hashlib,gzip,random,subprocess,math
import numpy as np
from scipy.ndimage import correlate,label
from scipy.spatial.distance import cdist
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p743-canny-hysteresis'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
rows=json.loads(raw);rng=random.Random(743)
cases=[dict(shape=rng.choice(['step','circle','slant']),noise=rng.uniform(0,.12),high=rng.uniform(.1,.25)) for _ in range(24)]
more=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.experiment(x.shape,x.noise,x.high))))"],input=json.dumps(cases),text=True,cwd=p))
N=40
def oracle(z):
 im=np.array(z['image']).reshape(N,N).astype(float);g=np.array([1,4,6,4,1])/16;sm=correlate(im,np.outer(g,g),mode='constant');sm[:2,:]=sm[-2:,:]=sm[:,:2]=sm[:,-2:]=0
 sx=np.outer([1,2,1],[-1,0,1])/(8*255);gx=correlate(sm,sx,mode='constant');gy=correlate(sm,sx.T,mode='constant')
 for a in [gx,gy]:a[:3,:]=a[-3:,:]=a[:,:3]=a[:,-3:]=0
 # exact integer numerator for direction ties, and compare squared magnitudes
 gxq=np.rint(gx*2040*256).astype(np.int64);gyq=np.rint(gy*2040*256).astype(np.int64);mag=gxq**2+gyq**2
 nms=np.zeros((N,N))
 for y in range(4,N-4):
  for x in range(4,N-4):
   if mag[y,x]==0:continue
   a=(math.degrees(math.atan2(gyq[y,x],gxq[y,x]))+180)%180
   dx,dy=[(1,0),(1,1),(0,1),(-1,1)][int((a+22.5)//45)%4]
   if mag[y,x]>=mag[y-dy,x-dx] and mag[y,x]>mag[y+dy,x+dx]:nms[y,x]=math.sqrt(mag[y,x])/(2040*256)
 # Use archived high precision stages as second independent connectivity input; NMS should align exactly within roundoff.
 assert np.max(abs(sm-np.array(z['smooth']).reshape(N,N)))<1e-11
 assert np.max(abs(gx-np.array(z['gx']).reshape(N,N)))<1e-14 and np.max(abs(gy-np.array(z['gy']).reshape(N,N)))<1e-14
 src=np.array(z['nms']).reshape(N,N)
 assert np.max(abs(nms-src))<1e-14
 strong=(src>=z['high'])&(src>0);weak=(src>=z['low'])&(src>0);cc,n=label(weak,np.ones((3,3)));out=np.isin(cc,np.unique(cc[strong]))&(cc>0);assert np.array_equal(strong,np.array(z['highMask']).reshape(N,N));assert np.array_equal(out,np.array(z['linked']).reshape(N,N));assert np.all(~strong|out)
 # verify geometric coverage independently by distance matrix
 for mask,key in [(strong,'highMetrics'),(out,'linkedMetrics')]:
  pts=np.argwhere(mask)[:,::-1];truth=np.asarray(z['truth']);cov=(np.any(cdist(truth,pts)<=1.5,axis=1).sum()/len(truth)) if len(pts) else 0
  assert abs(cov-z[key]['coverage'])<1e-12 and len(pts)==z[key]['count']
 return int(strong.sum()),int(out.sum())
total=np.array([oracle(z) for z in rows+more]).sum(axis=0)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True,accept_downloads=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for shape,noise,high in [('circle','0.12','0.18'),('step','0','0.10'),('slant','0.05','0.25')]:
   t.locator('#shape').select_option(shape);t.locator('#noise').select_option(noise);t.locator('#high').select_option(high)
   with t.expect_download() as down:t.locator('#download').click()
   z=json.loads(Path(down.value.path()).read_text());assert z['shape']==shape;oracle(z)
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(rows),'archived +',len(more),'fresh independent convolution, connected-components and truth-distance checks, total high/linked',total.tolist(),'dual UI exports PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
