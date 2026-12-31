import os,sys,hashlib,math
from pathlib import Path
from playwright.sync_api import sync_playwright
copy=Path(sys.argv[1]);sha=sys.argv[2];assert hashlib.sha256((copy/'index.html').read_bytes()).hexdigest()==sha
def expected(a,t1,t2,e1,e2,q):
 ss=[]
 for lo,hi,e in [(a,a+t1,e1),(a+t1,a+t1+t2,e2)]:
  n=2000;h=(hi-lo)/n;ss.append(sum((1 if i in [0,n] else 4 if i%2 else 2)/(2*math.pi*e*(lo+i*h)) for i in range(n+1))*h/3)
 v=q*sum(ss);return 1/sum(ss),v,q*v/2,q/(2*math.pi*(a+t1))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('1440',1440,900),('320',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((copy/'index.html').resolve().as_uri())
  for vals in [(.2,.1,2,1,10,-2),(2,2,.1,10,1,2),(.5,.5,.5,3,3,1),(.2,2,2,10,10,0),(1,.2,.4,2,5,-.3),(.7,1,1,1,1,1)]:
   for id,v in zip(['a','t1','t2','e1','e2','q'],vals):pg.locator('#'+id).fill(str(v))
   assert '等待' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html()
   pg.locator('#solve').click();obs=list(map(float,pg.locator('#metrics b').all_inner_texts()));assert len(obs)==4
   for x,y in zip(obs,expected(*vals)):assert abs(x-y)<8e-5*max(1,abs(y)),(x,y)
   assert pg.locator('#rows tr').count()==3
  pg.locator('#a').fill('0');pg.locator('#solve').click();assert '范围' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html()
  pg.locator('#reset').click();assert pg.locator('#chart polyline').count()==2;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p674-review-{name}.png',full_page=True);pg.close();print(name,'PASS 6 independent normalized radial cases',flush=True)
 b.close()
