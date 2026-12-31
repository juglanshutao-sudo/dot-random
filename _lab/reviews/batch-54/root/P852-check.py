from pathlib import Path
import sys,os,json,random,subprocess,hashlib,math
from scipy.integrate import quad
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p852-laplace-interface'
rng=random.Random(85254);params=[{'r':r,'g':g} for r in [.2,1.,2.5,5.] for g in [.1,1.,3.]]+[{'r':rng.uniform(.2,5),'g':rng.uniform(.1,3)} for _ in range(149)]
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(v))))"],input=json.dumps(params),text=True,cwd=p))
max_rel=0
for v,r in zip(params,res):
 rad,g=v['r'],v['g'];# independent numerical integration of area element over sphere and line traction around equator
 area=quad(lambda theta:2*math.pi*rad**2*math.sin(theta),0,math.pi,epsabs=1e-10)[0]
 force=quad(lambda phi:g*rad,0,2*math.pi,epsabs=1e-12)[0]
 disk=quad(lambda t:2*math.pi*t,0,rad)[0];dp=force/disk;energy=g*area
 for x,y in zip(r['values'],[dp,2*dp,energy,2*energy]):assert abs(x-y)<=1e-10*max(1,y)
 max_rel=max(max_rel,r['rows'][3][1])
assert max_rel<1e-8
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda e:net.append(e.url) if e.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#r').fill('2');t.locator('#g').fill('3');t.locator('#solve').click();assert [float(x) for x in t.locator('#metrics article b').all_inner_texts()[:2]]==[3.,6.]
  t.locator('#r').fill('0');t.locator('#solve').click();assert t.locator('#metrics article').count()==0
  t.locator('#reset').click();assert t.locator('#metrics article').count()==4
  assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(params),'independent sphere surface/line traction quadratures; max FD rel',max_rel,'real UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
