from pathlib import Path
import os,sys,json,math,random,subprocess,hashlib
from scipy.integrate import quad
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p756-bredt-single-cell-torsion'
rng=random.Random(756);cases=[dict(h=rng.uniform(.5,2),th=rng.uniform(.005,.025),tv=rng.uniform(.005,.025),t=rng.uniform(-2,2)) for _ in range(160)]+[dict(h=1,th=.01,tv=.01,t=0)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mx=0
for a,r in zip(cases,out):
 h,th,tv,T=[a[k] for k in ['h','th','tv','t']];per=2*(1+h);cuts=[1,1+h,2+h];thickness=lambda s:th if s<1 or 1+h<=s<2+h else tv
 S=quad(lambda s:1/thickness(s),0,per,points=cuts)[0];q=T/(2*h);J=(2*h)**2/S;rate=q*S/(2*h);energy=quad(lambda s:q*q/(2*thickness(s)),0,per,points=cuts)[0]
 for x,y in zip([J,q/th,q/tv,rate],r['values']):assert abs(x-y)<1e-10;mx=max(mx,abs(x-y))
 assert abs(r['rows'][2][1]-energy)<1e-10 and abs(r['rows'][3][1]-energy)<1e-10
 assert energy>=0
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errors=[];remote=[];t.on('pageerror',lambda e:errors.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for k,v in [('h','1'),('th','.01'),('tv','.02'),('t','0')]:t.locator('#'+k).fill(v)
  assert not t.locator('#metrics b').count();t.locator('#solve').click();v=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert abs(v[0]-4/300)<1e-7 and v[1:]==[0,0,0]
  t.locator('#t').fill('-1');t.locator('#solve').click();v=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert v[1:]==[-50,-25,-75]
  t.locator('#th').fill('0');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not errors and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh piecewise wall integrals and energy identity max absolute',mx,'real dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
