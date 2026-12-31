from pathlib import Path
import os,sys,hashlib
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[4]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for id,sha in zip([850,851],sys.argv[1:]):
  d=next(root.glob('p'+str(id)+'-*'));assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sha
  for w in [1440,320]:
   pg=b.new_page(viewport={'width':w,'height':900},offline=True);req=[];err=[];pg.on('request',lambda x:req.append(x.url));pg.on('pageerror',lambda x:err.append(str(x)))
   pg.goto((d/'index.html').as_uri())
   fields={'p':'4','x':'0','w':'2'} if id==850 else {'a':'1','b':'2','c':'3'}
   for k,v in fields.items():pg.fill('#'+k,v)
   assert pg.locator('#metrics b').count()==0
   pg.click('#solve');res=list(map(float,pg.locator('#metrics b').all_inner_texts()))
   assert res==([-0.5,10.5,0.,4.] if id==850 else [4.,5.,3.,11.]),res
   pg.fill('#'+next(iter(fields)),'-1');pg.click('#solve');assert pg.locator('#metrics b').count()==0
   pg.click('#reset');assert pg.locator('#metrics b').count()==4
   assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert not err and all(x.startswith('file:') for x in req)
   print(id,w,'PASS actual offline, expected numeric, stale invalid reset no overflow')
   pg.close()
 b.close()
