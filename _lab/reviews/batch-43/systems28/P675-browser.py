import os,sys,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
copy=Path(sys.argv[1]);sha=sys.argv[2];assert hashlib.sha256((copy/'index.html').read_bytes()).hexdigest()==sha
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('1440',1440,900),('320',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((copy/'index.html').resolve().as_uri())
  for a,z,c,lab,maxreal in [(3,3,1,'严格稳定',-1),(2,1.25,.25,'严格稳定',-.5),(2.6,1.73,8.79,'不稳定',.2),(2,3,6,'虚轴临界附近',0),(2,3,0,'零根临界',0),(3,2.25,.5,'严格稳定',None)]:
   for id,v in zip(['a','b','c'],[a,z,c]):pg.locator('#'+id).fill(str(v))
   assert '等待' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html()
   pg.locator('#solve').click();obs=pg.locator('#metrics b').all_inner_texts();assert len(obs)==4 and obs[0]==lab
   assert abs(float(obs[1])-(a*z-c))<1e-4;assert abs(float(obs[2])-(a*z-c)/a)<1e-4
   if maxreal is not None:assert abs(float(obs[3])-maxreal)<1e-4,(obs,maxreal)
   assert pg.locator('#rows tr').count()==4
  pg.locator('#a').fill('0');pg.locator('#solve').click();assert '范围' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html()
  pg.locator('#reset').click();pg.locator('#boundary').click();assert '虚轴临界附近' in pg.locator('#metrics b').first.inner_text()
  pg.locator('#unstable').click();assert '不稳定' in pg.locator('#metrics b').first.inner_text();pg.locator('#reset').click()
  assert pg.locator('#chart path').count()==4;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p675-review-{name}.png',full_page=True);pg.close();print(name,'PASS 6 independent polynomial cases and controls',flush=True)
 b.close()
