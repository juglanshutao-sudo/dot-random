from pathlib import Path
import sys,json,os
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(320,720),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},accept_downloads=True)
  errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  pg.locator('#n').fill('3');pg.locator('#edges').fill('0 1 8\n1 2 4\n1 0 9\n0 2 3\n2 0 7')
  assert pg.locator('#metrics').inner_text()=='' and '通过' not in pg.locator('#cert').inner_text()
  pg.locator('#run').click()
  assert pg.locator('#metrics b').first.inner_text()=='7'
  assert pg.locator('#metrics b').nth(1).inner_text()=='7'
  assert '通过' in pg.locator('#cert').inner_text()
  pg.locator('#edges').fill('0 1 0');pg.locator('#run').click()
  assert pg.locator('#metrics b').first.inner_text()=='0'
  pg.locator('#seed').fill('');pg.locator('#generate').click()
  assert pg.locator('#metrics').inner_text()=='' and '不能为空' in pg.locator('#error').inner_text()
  pg.locator('#sample').click()
  with pg.expect_download() as d:pg.locator('#export').click()
  assert json.loads(Path(d.value.path()).read_text())==json.loads((p/'evidence/experiment.json').read_text())
  assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: reverse edges/source-sink cycles, flow/cut7, disconnected zero, invalid generate clears, export exact, viewport/no network PASS')
  pg.close()
 b.close()
