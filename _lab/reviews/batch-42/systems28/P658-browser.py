import os,sys,hashlib,math
from pathlib import Path
from playwright.sync_api import sync_playwright
copy=Path(sys.argv[1]);sha=sys.argv[2];assert hashlib.sha256((copy/'index.html').read_bytes()).hexdigest()==sha
def expected(h1,h2,n,M):
 S=[0.,0.,0.]
 for lo,hi,e in [(0,h1,1),(h1,h1+h2,n)]:
  N=1000;h=(hi-lo)/N
  for i in range(N+1):
   y=lo+i*h;w=(1 if i in [0,N] else 4 if i%2 else 2)*h/3*e
   for j in range(3):S[j]+=w*y**j
 y=S[1]/S[0];I=S[2]-S[1]**2/S[0];k=M/I
 return y,I,k,-k*(h1-y)*(n-1)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('1440',1440,900),('320',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((copy/'index.html').resolve().as_uri())
  for vals in [(1,1,1,.01),(.2,.2,.2,.05),(3,.2,10,-.05),(.2,3,10,.01),(1,2,3,0),(3,3,.2,-.01)]:
   for id,v in zip(['h1','h2','n','M'],vals):pg.locator('#'+id).fill(str(v))
   assert '等待' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html()
   pg.locator('#solve').click();obs=list(map(float,pg.locator('#metrics b').all_inner_texts()));assert len(obs)==4
   for x,y in zip(obs,expected(*vals)):assert abs(x-y)<8e-5*max(1,abs(y)),(vals,x,y)
   assert pg.locator('#rows tr').count()==4
  pg.locator('#h1').fill('0');pg.locator('#solve').click();assert '范围' in pg.locator('#status').inner_text();assert not pg.locator('#metrics').inner_html()
  pg.locator('#reset').click();assert len(pg.locator('#metrics b').all_inner_texts())==4;assert pg.locator('#chart rect').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p658-review-{name}.png',full_page=True);pg.close();print(name,'PASS 6 independent normalized cases and controls',flush=True)
 b.close()
