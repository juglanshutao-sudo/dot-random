from pathlib import Path
import os,sys,math,json,hashlib,subprocess
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4];p=next(r.glob('p468-*'))
cases=[(L,m,t) for L in [.1,.25,1,3,10] for m in [.01,.4,2,10] for t in [1,4,20,45,60,79,80]]
z=json.loads(subprocess.check_output(['node','-e','const C=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>C.solve(...x))))',json.dumps(cases)],cwd=p,text=True))
def reference(L,m,t):
 # solve force equations via vertical / radial balance, then speed from a_r=v²/r
 a=math.radians(t);r=L*math.sin(a);h=math.sqrt(max(0,L*L-r*r));F=m*9.81*L/h;ar=(F*r/L)/m;v=math.sqrt(ar*r);T=2*math.pi*r/v;return r,T,F,v
for inp,out in zip(cases,z):
 expect=reference(*inp)
 for k,v in zip(['r','T','F','v'],expect):assert math.isclose(out[k],v,rel_tol=1e-12,abs_tol=1e-12),(inp,k,out[k],v)
 assert abs(out['vertical'])<1e-9 and abs(out['horizontal'])<1e-9
print(len(cases),'independent radial velocity/period and tension cases exact within tolerance')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (1440,320):
  c=b.new_context(viewport={'width':w,'height':900},offline=True);q=c.new_page();err=[];remote=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri())
  for inp in [(10,10,80),(.1,.01,1),(3,2,60)]:
   for label,v in zip(['#L','#m','#theta'],inp):q.locator(label).fill(str(v))
   assert q.locator('#metrics b').count()==0;q.locator('#solve').click()
   actual=list(map(float,q.locator('#metrics b').all_inner_texts()))
   for a,e in zip(actual,reference(*inp)):assert math.isclose(a,e,rel_tol=1e-4,abs_tol=1e-7)
   assert q.locator('#diagram circle').count()==4
   assert q.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.x+b.width<=v.x+v.width&&b.y>=v.y&&b.y+b.height<=v.y+v.height})')
  q.locator('#L').fill('0');q.locator('#solve').click();assert q.locator('#metrics b').count()==0
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not remote;c.close();print(w,'actual valid extremes/invalid/stale/geometry/width PASS')
 b.close()
print('P468 PASS SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
