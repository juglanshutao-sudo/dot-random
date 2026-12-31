import os,sys,hashlib,math
from pathlib import Path
from playwright.sync_api import sync_playwright
copy=Path(sys.argv[1]);sha=sys.argv[2];assert hashlib.sha256((copy/'index.html').read_bytes()).hexdigest()==sha
def integrate(i,v,R,t):
 N=4000;h=t/N
 def f(x):return v/R-x
 for _ in range(N):
  a=f(i);b=f(i+h*a/2);c=f(i+h*b/2);d=f(i+h*c);i+=h*(a+2*b+2*c+d)/6
 return i
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('1440',1440,900),('320',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((copy/'index.html').resolve().as_uri())
  for R,L,v1,v2,i0,s in [(.2,.2,5,-5,0,.2),(5,5,-5,5,5,5),(2,1,0,0,-4,2),(.5,2,1,1,2,1),(3,3,3,-3,-1,2),(1,2,0,5,0,.5)]:
   for id,v in zip(['R','L','v1','v2','i0','s'],[R,L,v1,v2,i0,s]):pg.locator('#'+id).fill(str(v))
   assert '等待' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html();pg.locator('#solve').click()
   i=integrate(i0,v1,R,s);end=integrate(i,v2,R,5);obs=list(map(float,pg.locator('#metrics b').all_inner_texts()));assert len(obs)==4
   for x,y in zip(obs,[L/R,i,end,L*end**2/2]):assert abs(x-y)<8e-5*max(1,abs(y)),(x,y)
  pg.locator('#R').fill('0');pg.locator('#solve').click();assert '范围' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html()
  pg.locator('#reset').click();assert pg.locator('#chart polyline').count()==2;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not err and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p690-review-{name}.png',full_page=True);pg.close();print(name,'PASS 6 independent normalized ODE cases',flush=True)
 b.close()
