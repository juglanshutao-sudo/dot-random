from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for opt in ['acute','obtuse','flat','right']:
   q.select_option('#preset',opt)
   if opt=='flat':assert '退化' in q.locator('#status').inner_text();continue
   for val in ['0','65','190','360']:
    q.locator('#angle').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input"))}',val)
    q.locator('#radial').evaluate('(e)=>{e.value=1.4;e.dispatchEvent(new Event("input"))}')
    assert '不在' in q.locator('#status').inner_text();q.click('#on');assert '共线' in q.locator('#status').inner_text()
  q.select_option('#preset','obtuse');q.locator('#angle').evaluate('(e)=>{e.value=120;e.dispatchEvent(new Event("input"))}');q.locator('#radial').evaluate('(e)=>{e.value=1.3;e.dispatchEvent(new Event("input"))}')
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'three geometry types, angles, off/on circle, invalid');q.close()
 b.close()
