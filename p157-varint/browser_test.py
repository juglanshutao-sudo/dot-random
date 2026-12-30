import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True,accept_downloads=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#values').fill('63,-64,63,-64');pg.locator('#run').click();assert '12 字节' in pg.locator('#raw').inner_text() and '15 字节' in pg.locator('#delta').inner_text()
  with pg.expect_download() as d: pg.locator('#rawdl').click()
  assert Path(d.value.path()).read_bytes()==b'ZZV1\x04\x00\x00\x00\x7e\x7f\x7e\x7f'
  pg.locator('#values').fill('2147483648');pg.locator('#run').click();assert 'int32' in pg.locator('#err').inner_text()
  pg.locator('#type').select_option('stable');pg.locator('#generate').click();assert '一致：是' in pg.locator('#delta').inner_text()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
