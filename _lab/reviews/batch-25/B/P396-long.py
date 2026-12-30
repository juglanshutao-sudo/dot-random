import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib
p=next(Path(__file__).resolve().parents[4].glob('p396-*'))
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':844});err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
  inp='{"z":"'+('中'*23992)+'"}';assert len(inp)==24000
  q.locator('#a').fill(inp);q.locator('#b').fill(inp);q.locator('#run').click();q.locator('#result').wait_for(state='visible')
  assert q.locator('#ca').inner_text()==inp and q.locator('#ha').inner_text().endswith(hashlib.sha256(inp.encode()).hexdigest())
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.evaluate('()=>{document.querySelector("#run").click();let e=document.querySelector("#a");e.value="";e.dispatchEvent(new Event("input"))}');q.wait_for_timeout(300);assert q.locator('#result').is_hidden()
  assert not err and all(x.startswith('file:') for x in req)
  print(w,'PASS 24000 UTF16 max and real WebCrypto hash, async invalidation');q.close()
 b.close()
