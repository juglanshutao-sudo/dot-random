import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import gzip,json,hashlib
p=next(Path(__file__).resolve().parents[4].glob('p347-*'))
raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment-original.sha256').read_text().split()[0]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [320,1440]:
  q=b.new_page(offline=True,viewport={'width':w,'height':844},accept_downloads=True);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.goto((p/'index.html').as_uri())
  q.locator('#seed').fill('4294967295');q.locator('#n').fill('1024');q.locator('#kind').select_option('nullheavy');q.locator('#run').click();q.locator('#result').wait_for(state='visible')
  with q.expect_download() as d:q.locator('#download').click()
  z=json.loads(d.value.path().read_text());assert z['seed']==4294967295 and len(z['data'])==1024
  for k in ['row','column']:
   x=gzip.decompress(bytes(z[k]['compressed']));assert len(x)==z[k]['raw'] and x==z['encoded'][k].encode()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  # invalidate pending compression in same JS task to prove stale cannot repopulate
  q.evaluate("""()=>{document.querySelector('#run').click();let x=document.querySelector('#seed');x.value='';x.dispatchEvent(new Event('input'));}""");q.wait_for_timeout(350);assert q.locator('#result').is_hidden() and q.locator('#download').is_disabled()
  print(w,'1024 nullheavy max seed export & asynchronous stale invalidation PASS');q.close()
 b.close()
