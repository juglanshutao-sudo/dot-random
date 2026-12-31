import os,sys,hashlib,math
from pathlib import Path
from playwright.sync_api import sync_playwright
copy=Path(sys.argv[1]);sha=sys.argv[2];assert hashlib.sha256((copy/'index.html').read_bytes()).hexdigest()==sha
def expected(a,s):
 N=50000;dt=math.pi/N;f=math.exp(-dt/a);v=1;lo=1;avg=0;obs=1
 for i in range(1,N+1):
  y=max(abs(math.cos(i*dt)),v*f);avg+=(v+y)*dt/2;lo=min(lo,y);v=y
  if i==round(s*N):obs=v
 return 1-lo,avg/math.pi,obs
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('1440',1440,900),('320',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((copy/'index.html').resolve().as_uri())
  for a,s in [(0.2,.25),(30,.5),(1,0),(8,.8),(2,1),(15,.95)]:
   for id,v in [('a',a),('s',s)]:pg.locator('#'+id).fill(str(v))
   assert '等待' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html();pg.locator('#solve').click()
   obs=pg.locator('#metrics b').all_inner_texts();assert len(obs)==4
   for x,y in zip(map(float,obs[:3]),expected(a,s)):assert abs(x-y)<1.2e-4,(a,s,x,y)
   if s in [0,1]:assert obs[3]=='导通'
  pg.locator('#a').fill('31');pg.locator('#solve').click();assert '范围' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html()
  pg.locator('#reset').click();assert len(pg.locator('#metrics b').all_inner_texts())==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors and all(x.startswith('file:') for x in req)
  assert pg.locator('#chart polyline').count()==2
  pg.screenshot(path=f'p643-review-{name}.png',full_page=True);pg.close();print(name,'PASS 6 independent normalized envelope cases and controls',flush=True)
 b.close()
