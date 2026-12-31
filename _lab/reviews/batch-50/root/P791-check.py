from pathlib import Path
import os,sys,json,hashlib,gzip,random,subprocess,math,bisect
import numpy as np
from scipy.stats import wasserstein_distance
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p791-histogram-matching'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0];rows=json.loads(raw)
rng=random.Random(791);cases=[dict(source=rng.choices(range(256),k=rng.randint(1,256)),target=rng.choices(range(256),k=rng.randint(1,256))) for _ in range(80)]+[dict(source=[5]*9,target=[10,20,30]),dict(source=[10,20,30],target=[100]*5)]
more=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>{let z=M.mapLevels(x.source,x.target);return {...x,...z,sourceMetrics:M.metrics(x.source,x.target),matchMetrics:M.metrics(z.matched,x.target),eqMetrics:M.metrics(z.equalized,x.target)}})))"],input=json.dumps(cases),text=True,cwd=p))
def oracle(z):
 s=z['source'];t=z['target'];S=sorted(s);T=sorted(t);n=len(s);m=len(t)
 eq=[];match=[]
 for k in range(256):
  c=bisect.bisect_right(S,k);eq.append((510*c+n)//(2*n));i=max(0,(c*m+n-1)//n-1);match.append(T[i])
 assert eq==z['eqLut'] and match==z['matchLut'] and [eq[x] for x in s]==z['equalized'] and [match[x] for x in s]==z['matched']
 for a,key in [(s,'sourceMetrics'),(z['equalized'],'eqMetrics'),(z['matched'],'matchMetrics')]:
  h=np.bincount(a,minlength=256)/len(a);g=np.bincount(t,minlength=256)/m;ref=dict(tv=float(abs(h-g).sum()/2),ks=float(max(abs(np.cumsum(h)-np.cumsum(g)))),w1=float(wasserstein_distance(a,t)/255),levels=len(set(a)))
  for k,v in ref.items():assert abs(z[key][k]-v)<1e-12
 return z['matchMetrics']['w1']-z['eqMetrics']['w1']
d=[oracle(z) for z in rows+more]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True,accept_downloads=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for s,target,size in [('ties','uniform','32'),('flat','constant','64'),('ramp','bright','64')]:
   t.locator('#source').select_option(s);t.locator('#target').select_option(target);t.locator('#size').select_option(size)
   with t.expect_download() as down:t.locator('#download').click()
   z=json.loads(Path(down.value.path()).read_text());assert z['sourceName']==s and z['n']==int(size);oracle(z)
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(rows),'archive +',len(more),'fresh unequal-length empirical sorted-rank quantiles, exact LUT and scipy normalized Wasserstein; matching−eq W1 range',min(d),max(d),'dual UI exports PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
