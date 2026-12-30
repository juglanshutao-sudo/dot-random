from pathlib import Path
import sys,os,json
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(320,720),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},accept_downloads=True)
  errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  # Alternative counterexample: higher density (3,5), two equal (2,3) fit aggregate capacity4.
  pg.locator('#items').fill('3 5\n2 3\n2 3\n5 100\n1 0');pg.locator('#capacity').fill('4')
  assert pg.locator('#metrics').inner_text()=='' and pg.locator('#cert').inner_text()==''
  pg.locator('#run').click()
  vals=pg.locator('#metrics b').all_inner_texts();assert vals[:3]==['6','5','1'],vals
  chosen=pg.locator('#table .chosen td:first-child').all_inner_texts();assert chosen==['#2','#3'],chosen
  pg.locator('#capacity').fill('');pg.locator('#run').click();assert '不能为空' in pg.locator('#err').inner_text()
  pg.locator('#sample').click();pg.locator('#items').fill('');pg.locator('#run').click()
  assert pg.locator('#metrics b').first.inner_text()=='0'
  pg.locator('#capacity').fill('1000');pg.locator('#items').fill('\n'.join(['1 10000']*60));pg.locator('#run').click()
  assert pg.locator('#metrics b').first.inner_text()=='600000'
  with pg.expect_download() as d:pg.locator('#export').click()
  assert json.loads(Path(d.value.path()).read_text())==json.loads((p/'evidence/experiment.json').read_text())
  pg.locator('#count').fill('');pg.locator('#gen').click();assert pg.locator('#metrics').inner_text()=='' and '不能为空' in pg.locator('#err').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: independent 6 vs5 counterexample, duplicate items select 2 and3, empty capacity rejects, empty list zero, max n/value, exact export, no network/errors/overflow')
  pg.close()
 b.close()
