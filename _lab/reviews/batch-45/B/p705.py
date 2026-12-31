import pathlib,sys,subprocess,json,math,os
import mpmath as mp
from playwright.sync_api import sync_playwright
p=pathlib.Path(sys.argv[1]);mp.mp.dps=70
cases=[dict(r=r,theta=t) for r in [1.1,1.234,4.57,12.34,1000,123456,1000000] for t in [0,1.1,30,89.999,90,90.001,134.37,180]]
v=json.loads(subprocess.check_output(['node','-e',f'const {{solve}}=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify({json.dumps(cases)}.map(solve)))']))
for case,out in zip(cases,v):
 r,t=map(lambda x:mp.mpf(str(x)),case.values());c=mp.cos(mp.pi*t/180)
 a=mp.sqrt(r*r+1-2*r*c);b=mp.sqrt(r*r+1+2*r*c)
 exact=0 if t==90 else 1/a-1/b;far=0 if t==90 else 2*c/(r*r)
 def close(got,ref): return math.isclose(got,float(ref),rel_tol=1e-10,abs_tol=1e-25)
 assert close(out['values'][0],exact),(case,out,exact)
 assert close(out['values'][1],far),(case,out,far)
 if t==90: assert out['values'][2] is None
 else: assert close(out['values'][2],abs((far-exact)/exact)) or abs(out['values'][2]-float(abs((far-exact)/exact)))<2e-15
print('mpmath independent',len(cases),'PASS')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in [1440,320]:
  c=b.new_context(viewport={'width':w,'height':900},offline=True);page=c.new_page();errors=[];remote=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:remote.append(r.url) if not r.url.startswith(('file:','data:')) else None)
  page.goto((p/'index.html').as_uri());page.fill('#r','12.34');page.fill('#theta','134.37');page.click('#solve')
  assert len(page.locator('#metrics b').all())==4
  assert float(page.locator('#metrics b').first.inner_text())<0
  page.fill('#theta','90');page.click('#solve');assert page.locator('#metrics b').nth(2).inner_text()=='不定义'
  page.fill('#r','1');page.click('#solve');assert page.locator('#metrics b').count()==0
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not remote
  print(w,'PASS');c.close()
 b.close()
