import os,sys,hashlib,math
from pathlib import Path
from playwright.sync_api import sync_playwright
copy=Path(sys.argv[1]);sha=sys.argv[2];assert hashlib.sha256((copy/'index.html').read_bytes()).hexdigest()==sha
def expected(n,r,g):
 N=4096;h=(r-1)/N;W=sum((1 if i in [0,N] else 4 if i%2 else 2)*(1+h*i)**(-n) for i in range(N+1))*h/3
 T=r*r**(-n);U=(T-1)/(g-1);return W,U,W+U,T
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('1440',1440,900),('320',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((copy/'index.html').resolve().as_uri())
  for n,r,g in [(1,4,1.4),(0,.25,1.1),(2,4,1.67),(1+1e-12,.25,1.4),(1.4,2,1.4),(1.2,1,1.4)]:
   for id,v in [('n',n),('r',r),('g',g)]:pg.locator('#'+id).fill(str(v))
   assert '等待' in pg.locator('#status').inner_text();assert pg.locator('#metrics').inner_html()==''
   pg.locator('#solve').click();obs=list(map(float,pg.locator('#metrics b').all_inner_texts()));assert len(obs)==4
   for x,y in zip(obs,expected(n,r,g)):assert abs(x-y)<8e-6*max(1,abs(y)),(x,y)
  pg.locator('#r').fill('5');pg.locator('#solve').click();assert '范围' in pg.locator('#status').inner_text();assert pg.locator('#metrics').inner_html()==''
  pg.locator('#reset').click();assert len(pg.locator('#metrics b').all_inner_texts())==4
  pg.locator('#near').click();assert abs(float(pg.locator('#metrics b').first.inner_text())-math.log(2))<1e-5
  pg.locator('#adia').click();assert abs(float(pg.locator('#metrics b').nth(2).inner_text()))<1e-10
  pg.locator('#reset').click();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors and all(x.startswith('file:') for x in req)
  assert pg.locator('#chart polyline').count()==3
  pg.screenshot(path=f'p642-review-{name}.png',full_page=True);pg.close();print(name,'PASS 6 independent pressure-work cases and controls',flush=True)
 b.close()
