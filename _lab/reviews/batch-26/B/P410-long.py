import os
from playwright.sync_api import sync_playwright
from pathlib import Path
p=next(Path(__file__).resolve().parents[4].glob('p410-*'))
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':844});err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
  prefix='attachment; filename="';name='a'*(8192-len(prefix)-1);h=prefix+name+'"'
  q.locator('#header').fill(h);q.locator('#run').click();assert name in q.locator('#selected').inner_text()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert q.locator('#selected').evaluate('(x)=>x.scrollWidth<=x.clientWidth')
  q.locator('#header').fill("attachment; filename*=UTF-8''"+'%2e%2e%2fsecret.txt');q.locator('#run').click();assert '路径' in q.locator('#warning').inner_text()
  assert not err and all(x.startswith('file:') for x in req);print(w,'PASS max8192 legal header and selected name wrapping; path warning');q.close()
 b.close()
