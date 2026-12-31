"""Independent review harness, actual file:// offline Chromium."""
import os,pathlib,json,hashlib,contextlib,sys
from playwright.sync_api import sync_playwright
def freeze(p,sha,version="0.1.0"):
 p=pathlib.Path(p);meta=json.loads((p/'project.json').read_text());a=hashlib.sha256((p/meta['entry']).read_bytes()).hexdigest()
 assert sha==a and meta['version']==version, (a,sha,meta)
 print(meta['id'],meta['version'],a,flush=True)
 return meta
def browsers(p,exercise):
 p=pathlib.Path(p)
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-dev-shm-usage'])
  for w in [1440,320]:
   c=b.new_context(viewport={'width':w,'height':900},offline=True,accept_downloads=True,device_scale_factor=1)
   page=c.new_page();errors=[];remote=[]
   page.on('pageerror',lambda e:errors.append(str(e)))
   page.on('request',lambda r:remote.append(r.url) if not r.url.startswith(('file:','data:','blob:')) else None)
   page.goto((p/'index.html').resolve().as_uri());detail=exercise(page,w)
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),w
   assert not errors and not remote,(errors,remote)
   print(w,'PASS',detail,flush=True);c.close()
  b.close()
