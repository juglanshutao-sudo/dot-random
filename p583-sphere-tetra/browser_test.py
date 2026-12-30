from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for n in ['8','12','16','24']:
   for r in ['.8','1','1.2']:
    q.locator('#n').select_option(n);q.locator('#r').select_option(r);q.locator('#run').click();assert '已提取' in q.locator('#status').inner_text()
    assert q.locator('#mesh').evaluate('c=>c.getContext("2d").getImageData(0,0,c.width,c.height).data.some(v=>v!==0)')
  q.locator('#angle').fill('70')
  with q.expect_download() as dl:q.locator('#obj').click()
  assert Path(dl.value.path()).read_text().startswith('# marching tetrahedra')
  q.locator('#n').select_option('16');assert q.locator('#obj').is_disabled();assert not q.locator('#metrics').inner_text();q.locator('#r').select_option('1');q.locator('#run').click()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'12 configs/rotate/OBJ/stale/no overflow');q.close()
 b.close()
