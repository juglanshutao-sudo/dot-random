from pathlib import Path
import os,sys,json,hashlib,gzip,random,subprocess
import numpy as np
from scipy.ndimage import correlate
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p759-otsu-sauvola'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0];rows=json.loads(raw)
rng=random.Random(759);cases=[dict(shape=rng.choice(['strokes','blocks']),grade=rng.randint(0,140),noise=rng.randint(0,28),w=rng.choice([9,15,25])) for _ in range(30)]
more=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.experiment(x.shape,x.grade,x.noise,x.w))))"],input=json.dumps(cases),text=True,cwd=p))
def metrics(mask,truth):
 tp=int(np.sum(mask&truth));fp=int(np.sum(mask&~truth));fn=int(np.sum(~mask&truth));tn=int(np.sum(~mask&~truth))
 return dict(tp=tp,fp=fp,fn=fn,tn=tn,precision=tp/(tp+fp) if tp+fp else None,recall=tp/(tp+fn) if tp+fn else None,iou=tp/(tp+fp+fn) if tp+fp+fn else None,f1=2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else None)
def oracle(z):
 im=np.array(z['image'],dtype=np.float64).reshape(48,48);truth=np.array(z['truth'],dtype=bool).reshape(48,48);n=im.size;total=int(im.sum())
 best=(-1,1);thr=int(im.flat[0])-1
 for t in range(255):
  a=im<=t;l=int(a.sum())
  if l==0 or l==n:continue
  s=int(im[a].sum());num=(s*n-total*l)**2;den=l*(n-l)
  if num*best[1]>best[0]*den:best=(num,den);thr=t
 assert thr==z['threshold']
 w=z['w'];ker=np.ones((w,w));cnt=correlate(np.ones_like(im),ker,mode='constant');s=correlate(im,ker,mode='constant')/cnt;v=correlate(im*im,ker,mode='constant')/cnt-s*s;T=s*(1+.2*(np.sqrt(np.maximum(v,0))/128-1))
 err=float(np.max(abs(T-np.array(z['thresholdMap']).reshape(48,48))));assert err<1e-10
 gm=im<=thr;lm=im<=T;assert np.array_equal(gm,np.array(z['global']).reshape(48,48));assert np.array_equal(lm,np.array(z['local']).reshape(48,48))
 for mask,key in [(gm,'globalMetrics'),(lm,'localMetrics')]:
  for k,v in metrics(mask,truth).items():
   if v is None:assert z[key][k] is None
   else:assert abs(v-z[key][k])<1e-12
 return err,z['localMetrics']['iou']-z['globalMetrics']['iou']
values=[oracle(z) for z in rows+more];mx=max(z[0] for z in values)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True,accept_downloads=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for shape,grade,noise,window in [('strokes','0','0','9'),('blocks','140','28','25'),('strokes','80','12','15')]:
   t.locator('#shape').select_option(shape);t.locator('#grade').select_option(grade);t.locator('#noise').select_option(noise);t.locator('#window').select_option(window)
   with t.expect_download() as down:t.locator('#download').click()
   z=json.loads(Path(down.value.path()).read_text());assert z['shape']==shape;oracle(z)
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(rows),'archive +',len(more),'fresh exact rational Otsu and direct clipped windows max',mx,'observed IoU delta range',min(z[1] for z in values),max(z[1] for z in values),'dual UI exports PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
