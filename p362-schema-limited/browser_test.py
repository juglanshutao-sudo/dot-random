from playwright.sync_api import sync_playwright
from pathlib import Path
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});req=[];err=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert q.locator('.error').count()==3
 q.locator('#instance').fill('{"id":3,"tags":["demo"]}');assert q.locator('#results').is_hidden();q.locator('#run').click();assert '通过' in q.locator('#status').inner_text()
 q.locator('#schema').fill('{"additionalProperties":false}');q.locator('#instance').fill('{"'+('a'*4000)+'":1}');q.locator('#run').click();assert q.locator('.error').count()==1
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');
  q.locator('#instance').fill('{"extra":1}');q.locator('#run').click();q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 q.locator('#schema').fill('{"$ref":"https://example.invalid"}');q.locator('#run').click();assert q.locator('#results').is_hidden() and '不支持' in q.locator('#status').inner_text()
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual browser precise errors, valid instance, long path wraps, unsupported external ref no fetch, offline dual widths');b.close()
