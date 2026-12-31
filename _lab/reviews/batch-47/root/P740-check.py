from pathlib import Path
import sys,os,json,cmath,math,random,subprocess,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p740-planar-vane-momentum'
rng=random.Random(740);cases=[dict(ratio=rng.uniform(.1,1),angle=rng.choice([-180,0,180,rng.uniform(-180,180)])) for _ in range(160)]+[dict(ratio=1,angle=0)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mx=0
for a,r in zip(cases,out):
 vin=complex(1);vout=cmath.rect(a['ratio'],math.radians(a['angle']));f=vin-vout;ref=[f.real,f.imag,abs(f)]
 for x,y in zip(ref,r['values']):assert abs(x-y)<1e-12;mx=max(mx,abs(x-y))
 assert (r['values'][3] is None) if abs(f)==0 else abs(r['values'][3]-math.degrees(cmath.phase(f)))<1e-10
 # normalized momentum balance and action/reaction
 assert abs(complex(r['rows'][2][1],r['rows'][3][1])+f)<1e-12
 assert abs(abs(f)**2-(1+a['ratio']**2-2*vout.real))<1e-12
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errors=[];remote=[];t.on('pageerror',lambda e:errors.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#ratio').fill('1');t.locator('#angle').fill('0');assert not t.locator('#metrics b').count();t.locator('#solve').click();a=t.locator('#metrics b').all_inner_texts();assert [float(x) for x in a[:3]]==[0,0,0] and a[3]=='不定义'
  t.locator('#angle').fill('-90');t.locator('#solve').click();a=t.locator('#metrics b').all_inner_texts();assert abs(float(a[0])-1)<1e-7 and abs(float(a[1])-1)<1e-7 and abs(float(a[3])-45)<1e-6
  t.locator('#ratio').fill('0');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not errors and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh complex momentum-vector and action/reaction cases, max',mx,'dual offline UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
