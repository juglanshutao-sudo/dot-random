import os,sys,hashlib,math
from pathlib import Path
from playwright.sync_api import sync_playwright
copy=Path(sys.argv[1]);sha=sys.argv[2];assert hashlib.sha256((copy/'index.html').read_bytes()).hexdigest()==sha
def focus(y,shape):
 x=1-math.sqrt(1-y*y) if shape=='sphere' else y*y/2
 nx,ny=(1-x,-y) if shape=='sphere' else (1,-y)
 norm=math.hypot(nx,ny);nx/=norm;ny/=norm
 rx=-1+2*nx*nx;ry=2*nx*ny
 return x-y*rx/ry
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('1440',1440,900),('320',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((copy/'index.html').resolve().as_uri())
  for a,n in [(.02,2),(.65,8),(.1,3),(.3,6),(.4,4),(.55,7)]:
   pg.locator('#h').fill(str(a));pg.locator('#num').fill(str(n));assert '等待' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html();pg.locator('#solve').click()
   v=focus(a,'sphere');obs=list(map(float,pg.locator('#metrics b').all_inner_texts()));assert len(obs)==4
   for x,y in zip(obs,[v,focus(a,'para'),.5,.5-v]):assert abs(x-y)<8e-5*max(1,abs(y)),(x,y)
   assert pg.locator('#chart circle').count()==2*n
  pg.locator('#h').fill('0');pg.locator('#solve').click();assert '范围' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html()
  pg.locator('#reset').click();assert pg.locator('#chart circle').count()==10
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not err and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p691-review-{name}.png',full_page=True);pg.close();print(name,'PASS 6 independent geometric reflection cases',flush=True)
 b.close()
