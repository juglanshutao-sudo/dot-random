from pathlib import Path
import sys,os,hashlib,json,math,cmath,random,subprocess
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p721-harmonic-thermal-penetration'
rng=random.Random(721)
cases=[dict(a=rng.uniform(.1,10),period=rng.uniform(1,3600),depth=rng.choice([0,4,rng.uniform(0,4)]),n=rng.randint(16,320)) for _ in range(180)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p))
mx=0;phase=0
for x,z in zip(cases,out):
 h=8/x['n'];k=cmath.acosh(1+1j*h*h)
 def at(i):return cmath.sinh((x['n']-i)*k)/cmath.sinh(x['n']*k)
 i=math.floor(x['depth']/h);frac=x['depth']/h-i;interp=at(i)*(1-frac)+at(i+1)*frac
 exact=math.exp(-x['depth']);num=abs(interp);ph=cmath.phase(interp);ph+=2*math.pi*round((-x['depth']-ph)/(2*math.pi))
 delta=math.sqrt(x['a']*x['period']/math.pi)
 assert abs(z['values'][0]-delta)<1e-12 and abs(z['values'][1]-exact)<1e-14 and abs(z['values'][3]+x['depth'])<1e-14
 assert abs(z['values'][2]-num)<2e-12 and abs(z['rows'][1][1]-ph)<2e-11
 mx=max(mx,abs(z['values'][2]-num));phase=max(phase,abs(z['rows'][1][1]-ph))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];remote=[];t.on('pageerror',lambda e:errs.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None)
  t.goto((p/'index.html').as_uri());t.locator('#a').fill('1');t.locator('#period').fill('100');t.locator('#depth').fill('0');assert not t.locator('#metrics b').count();t.locator('#solve').click();v=[float(s) for s in t.locator('#metrics b').all_inner_texts()];assert abs(v[0]-math.sqrt(100/math.pi))<1e-5 and v[1:]==[1,1,0]
  t.locator('#depth').fill('4');t.locator('#n').fill('320');t.locator('#solve').click();v=[float(s) for s in t.locator('#metrics b').all_inner_texts()];assert abs(v[1]-math.exp(-4))<1e-8 and abs(v[2]-v[1])<1e-4
  t.locator('#n').fill('16.5');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not errs and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print('180 fresh complex Chebyshev/hyperbolic discrete boundary solutions; maximum amplitude difference',mx,'phase difference',phase,'real offline dual viewport PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
