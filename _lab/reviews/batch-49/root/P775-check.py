from pathlib import Path
import os,sys,json,hashlib,gzip,random,subprocess,math
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.ndimage import correlate,minimum_filter,maximum_filter
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p775-bilateral-gaussian'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0];rows=json.loads(raw)
rng=random.Random(775);cases=[dict(shape=rng.choice(['step','box','stripes']),noise=rng.uniform(0,.15),sigma=rng.choice([1,2]),range=rng.uniform(.04,.35)) for _ in range(24)]
more=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.experiment(x.shape,x.noise,x.sigma,x.range))))"],input=json.dumps(cases),text=True,cwd=p))
def metrics(a,truth):
 flat=minimum_filter(truth,size=3,mode='nearest')==maximum_filter(truth,size=3,mode='nearest')
 td=[np.abs(np.diff(truth,axis=d)) for d in [0,1]];ad=[np.abs(np.diff(a,axis=d)) for d in [0,1]];edge=[x>0 for x in td];cnt=sum(int(x.sum()) for x in edge)
 return dict(rmse=np.sqrt(np.mean((a-truth)**2)),flatRmse=np.sqrt(np.mean((a[flat]-truth[flat])**2)) if flat.any() else None,flatN=int(flat.sum()),edgeContrast=sum(float(x[m].sum()) for x,m in zip(ad,edge))/cnt if cnt else None,trueContrast=sum(float(x[m].sum()) for x,m in zip(td,edge))/cnt if cnt else None,edgeN=cnt)
def oracle(z):
 im=np.asarray(z['image']).reshape(33,33);truth=np.asarray(z['clean']).reshape(33,33);s,R=z['sigma'],z['range'];d=math.ceil(3*s);x,y=np.mgrid[-d:d+1,-d:d+1];g=np.exp(-(x*x+y*y)/(2*s*s));W=sliding_window_view(np.pad(im,d,constant_values=np.nan),g.shape);valid=np.isfinite(W);arr=np.nan_to_num(W)
 ga=correlate(im,g,mode='constant')/correlate(np.ones_like(im),g,mode='constant');weight=np.where(valid,np.exp(-((arr-im[:,:,None,None])**2)/(2*R*R))*g,0);bi=(weight*arr).sum(axis=(2,3))/weight.sum(axis=(2,3))
 err=max(float(np.max(abs(ga-np.array(z['gaussian']).reshape(33,33)))),float(np.max(abs(bi-np.array(z['bilateral']).reshape(33,33)))));assert err<1e-12
 for a,k in [(im,'inputMetrics'),(ga,'gaussianMetrics'),(bi,'bilateralMetrics')]:
  for q,v in metrics(a,truth).items():
   if v is None:assert z[k][q] is None
   else:assert abs(v-z[k][q])<1e-12
 return err,z['bilateralMetrics']['rmse']-z['gaussianMetrics']['rmse']
values=[oracle(z) for z in rows+more];mx=max(v[0] for v in values)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True,accept_downloads=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for shape,noise,sigma,r in [('step','0','1','0.04'),('box','0.15','2','0.35'),('stripes','0.05','1','0.12')]:
   t.locator('#shape').select_option(shape);t.locator('#noise').select_option(noise);t.locator('#sigma').select_option(sigma);t.locator('#range').select_option(r)
   with t.expect_download() as down:t.locator('#download').click()
   z=json.loads(Path(down.value.path()).read_text());assert z['shape']==shape;oracle(z)
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(rows),'archive +',len(more),'fresh independent vector clipped windows and metric checks, max',mx,'observed bilateral−gaussian RMSE delta range',min(v[1] for v in values),max(v[1] for v in values),'dual actual exports PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
