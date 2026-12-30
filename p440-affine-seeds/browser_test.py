import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':950},accept_downloads=True);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for name in ('triangle','spiral','lattice'):
   q.select_option('#preset',name);assert '16,000' in q.locator('#status').inner_text()
   a=q.locator('canvas').evaluate('(e)=>e.toDataURL()');q.click('#draw');assert q.locator('canvas').evaluate('(e)=>e.toDataURL()')==a
  q.fill('#seed','12');assert q.locator('#save').is_disabled();q.click('#draw');assert not q.locator('#save').is_disabled()
  # malformed / noncontracting matrices clear output
  q.locator('.map input').nth(0).fill('.95');q.locator('.map input').nth(1).fill('.95');q.click('#draw');assert q.locator('#save').is_disabled() and '奇异值' in q.locator('#status').inner_text()
  q.select_option('#preset','spiral');q.fill('#count','1000');q.click('#draw');assert '1,000' in q.locator('#status').inner_text();q.fill('#count','16000');q.click('#draw')
  with q.expect_download() as got:q.click('#save')
  assert Path(got.value.path()).read_bytes()[:8]==b'\x89PNG\r\n\x1a\n'
  assert not errs and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'three deterministic presets, stale state, rejected invalid norm, PNG signature, no overflow')
 b.close()
