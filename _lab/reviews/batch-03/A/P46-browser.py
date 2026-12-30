from pathlib import Path
import json,os,sys
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'], args=['--no-sandbox'])
 for w,h in [(320,720),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},accept_downloads=True)
  errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  for k,v in {'m':'32','k':'16','n':'0','q':'100','seed':'4294967295'}.items(): pg.locator('#'+k).fill(v)
  pg.locator('#run').click()
  pg.locator('#key').fill('雪🐧')
  pg.locator('#check').click()
  assert '确定不存在' in pg.locator('#lookup').inner_text(),pg.locator('#lookup').inner_text()
  pg.locator('#insert').click();pg.locator('#insert').click()
  assert '真实命中' in pg.locator('#lookup').inner_text()
  assert pg.locator('#metrics b').first.inner_text()=='1'
  with pg.expect_download() as d:pg.locator('#export').click()
  assert json.loads(Path(d.value.path()).read_text())==json.loads((p/'evidence/experiment.json').read_text())
  pg.locator('#n').fill('');assert pg.locator('#metrics').inner_text()==''
  pg.locator('#run').click();assert '不能为空' in pg.locator('#error').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: empty filter, Unicode and duplicate insertion, exact export, invalidation, no network/page errors, viewport fit PASS')
  pg.close()
 b.close()
