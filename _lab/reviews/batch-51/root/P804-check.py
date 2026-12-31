from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p804-rigid-vessel-same-gas-equilibrium'
rng=random.Random(804)
cases=[dict(x=rng.uniform(.1,.9),v=rng.uniform(.1,.9),t1=rng.uniform(200,800),t2=rng.uniform(200,800),cv=rng.uniform(1.5,3),V=rng.uniform(10,100)) for _ in range(120)]+[dict(x=.4,v=.4,t1=300,t2=300,cv=1.5,V=20),dict(x=.4,v=.8,t1=300,t2=300,cv=1.5,V=20)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mx=0
for c,a in zip(cases,out):
 x,v,t1,t2,cv,V=[c[k] for k in ('x','v','t1','t2','cv','V')];R=8.314462618;T=x*t1+(1-x)*t2
 # Direct extensive entropy using S = nR(cv ln T + ln(V/n)) + constant*n; no distinct species.
 Sf=R*(cv*math.log(T)+math.log(V));Si=R*(x*(cv*math.log(t1)+math.log(V*v/x))+(1-x)*(cv*math.log(t2)+math.log(V*(1-v)/(1-x))))
 expected=[T,R*T/V,Sf-Si,0]
 mx=max(mx,max(abs(y-z) for y,z in zip(expected,a['values'])));assert max(abs(y-z) for y,z in zip(expected,a['values']))<1e-10 and a['values'][2]>=-1e-12
assert abs(out[-2]['values'][2])<1e-12 and out[-1]['values'][2]>0
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for k,v in [('x','0.4'),('v','0.4'),('t1','300'),('t2','300'),('cv','1.5'),('V','20')]:t.locator('#'+k).fill(v)
  t.locator('#solve').click();m=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert abs(m[0]-300)<1e-6 and abs(m[1]-124.716939)<1e-4 and abs(m[2])<1e-8
  t.locator('#v').fill('0.8');t.locator('#solve').click();assert float(t.locator('#metrics b').nth(2).inner_text())>0
  t.locator('#V').fill('0');t.locator('#solve').click();assert not t.locator('#metrics b').count()
  t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'independent extensive entropy checks, max deviation',mx,'equal T & specific volume zero entropy vs pressure unequal positive; actual dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
