import os,pathlib,json,gzip,hashlib
from playwright.sync_api import sync_playwright
from oracle import verify
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
  assert page.locator('#out').is_visible();rows=json.loads(page.evaluate('JSON.stringify(experiment())'));assert len(rows)==160
  for r in rows:verify(r)
  page.locator('#capacity').fill('1');assert page.locator('#out').is_hidden();page.locator('#run').click();assert '停止' in page.locator('#fixedInfo').inner_text() and '完全一致' in page.locator('#adaptiveInfo').inner_text() and '字节不同' in page.locator('#naiveInfo').inner_text()
  page.locator('#trace').select_option('adaptive');assert page.locator('#steps tr').count()>0
  page.locator('#text').fill('"\\ud800A"');page.locator('#run').click();assert '替换 1' in page.locator('#wholeInfo').inner_text()
  page.locator('#text').fill('123');page.locator('#run').click();assert page.locator('#out').is_hidden()
  page.locator('#text').fill(json.dumps('🌿'*512,ensure_ascii=True));page.locator('#capacity').fill('0');page.locator('#run').click();assert '完全一致' in page.locator('#adaptiveInfo').inner_text();assert '展示前80次' in page.locator('#traceInfo').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.locator('#capacity').fill('3');page.locator('#case').select_option('5')
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
  if w==1440:
   raw=json.dumps({'browser':b.version,'samples':rows},ensure_ascii=True,separators=(',',':')).encode();(root/'evidence/experiment.json.gz').write_bytes(gzip.compress(raw,mtime=0));(root/'evidence/experiment.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
  page.close()
 b.close()
print('320 actual native comparison cases across widths verified against independent Python scalar/buffer oracle, including lone/astral/combining; controls, max length, zero, no overflow PASS')
