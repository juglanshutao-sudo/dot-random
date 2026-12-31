import os,sys,hashlib,math
from pathlib import Path
from playwright.sync_api import sync_playwright
copy=Path(sys.argv[1]);sha=sys.argv[2];assert hashlib.sha256((copy/'index.html').read_bytes()).hexdigest()==sha
def node(a,b,v1,v2):
 p=v2/(1+1/b);return p+a*(p-v1)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('1440',1440,900),('320',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((copy/'index.html').resolve().as_uri())
  for a,z,cm,d in [(.2,10,-3,2),(10,.2,3,-2),(1,1,2,1),(2,2.1,0,0),(4,2,0,1),(8,8,0,-1)]:
   for id,v in zip(['a','b','cm','d'],[a,z,cm,d]):pg.locator('#'+id).fill(str(v))
   assert '等待' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html();pg.locator('#solve').click()
   obs=pg.locator('#metrics b').all_inner_texts();assert len(obs)==4
   ac=node(a,z,1,1);ad=node(a,z,-.5,.5);out=node(a,z,cm-d/2,cm+d/2)
   for x,y in [(float(obs[0]),ac),(float(obs[1]),ad),(float(obs[3]),out)]:assert abs(x-y)<8e-5*max(1,abs(y))
   if a==z:assert obs[2]=='∞'
   else:assert abs(float(obs[2])-20*math.log10(abs(ad/ac)))<8e-5*max(1,abs(float(obs[2])))
   assert pg.locator('#rows tr').count()==6
  pg.locator('#a').fill('11');pg.locator('#solve').click();assert '范围' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html()
  pg.locator('#reset').click();pg.locator('#match').click();assert pg.locator('#metrics b').nth(2).inner_text()=='∞'
  pg.locator('#reset').click();assert pg.locator('#chart rect').count()==3;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p659-review-{name}.png',full_page=True);pg.close();print(name,'PASS 6 independent abstract node cases and controls',flush=True)
 b.close()
