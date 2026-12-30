from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json,gzip
p=Path(__file__).parent;rows=json.loads(gzip.decompress((p/'evidence/raw.json.gz').read_bytes()))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for r in rows:
   a.locator('#case').select_option(str(r['id']))
   for k in ['n','unique']:assert int(a.locator(f'#metrics [data-k="{k}"]').inner_text())==r[k]
   for key,id in [('mc','mm'),('jm','jmstat')]:
    for k in ['comp','turn','tie']:assert int(a.locator(f'#{id} [data-k="{k}"]').inner_text())==r[key][k]
   assert int(a.locator('#metrics [data-k=h]').inner_text())==len(r['truth'])
  with a.expect_download() as dl:a.locator('#export').click()
  assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS all 54 actual configurations raw counts/degenerate paths/CSV')
 b.close()
