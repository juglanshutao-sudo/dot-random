from pathlib import Path
from playwright.sync_api import sync_playwright
import os,csv
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for wid,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':wid,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  r=list(csv.DictReader(open(p/'evidence/experiment.csv')))
  for k in ['diff','revD','revB','ties','badD','badB']:assert int(a.locator(f'#summary [data-k="{k}"]').inner_text())==sum(int(v[k])>0 for v in r)
  for x,y,X,Y in [(0,0,2,1),(-12,12,12,-12),(3,3,3,3),(8,7,1,0)]:
   for k,v in zip(['x','y','X','Y'],[x,y,X,Y]):a.locator('#'+k).fill(str(v))
   assert int(a.locator('#metrics [data-k=count]').inner_text())==max(abs(X-x),abs(Y-y))+1
   a.locator('#reverse').click();assert a.locator('#x').input_value()==str(X)
  a.locator('#x').fill('');assert not a.locator('#metrics b').count();a.locator('#x').fill('13');assert not a.locator('#metrics b').count()
  with a.expect_download() as dl:a.locator('#export').click()
  assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(wid,'PASS independent CSV aggregate UI, endpoint reverse, negative/same-point, invalid, exact CSV')
 b.close()
