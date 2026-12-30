import os,pathlib,json,gzip,hashlib
from playwright.sync_api import sync_playwright
from oracle import verify
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri());assert page.locator('#out').is_visible(),page.locator('#status').inner_text()
  all=page.evaluate('experiment()');assert len(all)==192
  for k in all:verify(k)
  page.locator('#text').fill('');assert page.locator('#out').is_hidden();page.locator('#run').click();assert page.locator('#out').is_hidden()
  page.locator('#case').select_option('3');assert page.locator('#out').is_visible()
  page.locator('#width').fill('140');assert page.locator('#out').is_hidden();page.locator('#run').click();assert page.locator('#out').is_visible()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.locator('#text').fill('山'*160);page.locator('#run').click();assert page.locator('#out').is_visible()
  page.locator('#width').fill('220');page.locator('#case').select_option('1');assert page.locator('#out').is_visible()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  if w==1440:
   raw=json.dumps({'browser':b.version,'samples':all},ensure_ascii=False,separators=(',',':')).encode();(root/'evidence/experiment.json.gz').write_bytes(gzip.compress(raw,mtime=0));(root/'evidence/experiment.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 b.close()
print('384 native input conditions / 1152 text layouts across widths, character Range geometry and metrics independently recomputed; stale edit, invalid, max text, long word and viewport PASS')
