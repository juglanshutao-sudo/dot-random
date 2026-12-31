from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib,cmath
import mpmath as mp
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p833-tir-phase-retardance'
rng=random.Random(833);cases=[dict(eta=rng.uniform(.5,.95),u=rng.choice([0,1,1e-12,1e-8,.01,rng.random()])) for _ in range(120)]+[dict(eta=e,u=u) for e in [.5,.67,.95] for u in [0,1e-12,1e-5,.25,1]]
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mp.mp.dps=60;err=0;rel=0;near=0;maxdelta=0
for x,r in zip(cases,res):
 eta,u=mp.mpf(str(x['eta'])),mp.mpf(str(x['u']));tc=mp.asin(eta);theta=tc+(mp.pi/2-tc)*u;g=mp.sqrt(max(0,mp.sin(theta)**2-eta**2)) if u else mp.mpf(0);c=mp.cos(theta) if u!=1 else 0
 vals=[]
 for A in [c,eta**2*c]:
  refl=(A-1j*g)/(A+1j*g)
  phase=mp.arg(refl)
  if phase>0:phase-=2*mp.pi
  if u==0:phase=0
  vals.append(float(phase*180/mp.pi));assert abs(abs(refl)-1)<mp.mpf('1e-45')
 expected=[vals[0],vals[1],vals[1]-vals[0],float(1/g) if g else None]
 for a,b in zip(expected,r['values']):
  if a is None:assert b is None
  else:
   if abs(a)<1000:err=max(err,abs(a-b));assert abs(a-b)<1e-8
   else:rel=max(rel,abs(a-b)/abs(a));assert abs(a-b)/abs(a)<1e-8
 near=max(near,abs(r['rows'][4][1]-r['values'][1]));maxdelta=max(maxdelta,abs(r['values'][2]));assert r['rows'][2][1]<1e-12
assert near>100 and maxdelta>1
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();e=[];net=[];t.on('pageerror',lambda q:e.append(str(q)));t.on('request',lambda q:net.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#eta').fill('0.67');t.locator('#u').fill('0.3');t.locator('#solve').click();m=[float(v) for v in t.locator('#metrics b').all_inner_texts()];assert m[1]<m[0]<0 and m[2]<0 and m[3]>0
  t.locator('#u').fill('1');t.locator('#solve').click();m=[float(v) for v in t.locator('#metrics b').all_inner_texts()];assert abs(m[0]+180)<1e-7 and abs(m[1]+180)<1e-7 and abs(m[2])<1e-7
  t.locator('#eta').fill('1');t.locator('#solve').click();assert not t.locator('#metrics b').count()
  t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not e and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),'fresh 60-digit direct complex Fresnel ratios, maximum phase/finite-depth absolute delta',err,'large depth relative delta',rel,'near-critical extrapolation error',near,'max TE/TM phase split',maxdelta,'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
