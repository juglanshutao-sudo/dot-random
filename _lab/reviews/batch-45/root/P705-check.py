from pathlib import Path
import os,sys,json,hashlib,csv,random,subprocess,mpmath as mp,math
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p705-dipole-far-field'
mp.mp.dps=85
def reference(r,t):
 r=mp.mpf(r);t=mp.mpf(t);x=r*mp.cos(t*mp.pi/180);y=r*mp.sin(t*mp.pi/180)
 return 1/mp.sqrt((x-1)**2+y*y)-1/mp.sqrt((x+1)**2+y*y) if t!=90 else mp.mpf(0)
data=list(csv.DictReader((p/'evidence/reference.csv').open()));mx=0
for a in data:
 z=reference(float(a['r']),float(a['theta']));err=abs(mp.mpf(float(a['stable']))-z);assert err<=max(mp.mpf('1e-26'),abs(z)*mp.mpf('1e-7'));mx=max(mx,float(err))
rng=random.Random(705);cases=[dict(r=1.1*(1e6/1.1)**rng.random(),theta=rng.choice([90,90-1e-8,90+1e-8,rng.uniform(0,180)])) for _ in range(120)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(p=>M.solve(p))))"],cwd=p,input=json.dumps(cases),text=True))
for a,r in zip(cases,out):
 z=reference(a['r'],a['theta']);v,far,rel,naive=r['values'];err=abs(mp.mpf(v)-z);assert err<=max(mp.mpf('1e-26'),abs(z)*mp.mpf('1e-7'));mx=max(mx,float(err));assert (rel is None) if z==0 else abs(mp.mpf(rel)-abs(mp.mpf(far)-z)/abs(z))<mp.mpf('1e-7')
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#r').fill('1000000');t.locator('#theta').fill('90');assert not t.locator('#metrics b').count();t.locator('#solve').click();assert float(t.locator('#metrics b').first.inner_text())==0;t.locator('#r').fill('1');t.locator('#solve').click();assert not t.locator('#metrics b').count() and not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(out),'fresh 85-digit Cartesian direct distance potential; max abs',mx,'dual real UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
