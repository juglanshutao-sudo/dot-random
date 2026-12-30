import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());cells=page.locator('#board button')
  page.locator('#seed').fill('');page.locator('#level').select_option('1')
  assert cells.count()==0 and page.locator('#hint').is_disabled()
  page.locator('#flag').click();assert cells.count()==0 and '请输入' in page.locator('#status').inner_text()
  page.locator('#seed').fill('0');page.locator('#new').click()
  assert cells.count()==81 and '种子 0' in page.locator('#status').inner_text()
  page.locator('#open').click();cells.nth(40).click();assert '已揭开 0' in cells.nth(40).get_attribute('aria-label')
  # Flag a currently unknown cell and remove it by context click.
  idx=next(i for i in range(81) if '未揭开' in cells.nth(i).get_attribute('aria-label'))
  cells.nth(idx).click(button='right');assert '标雷' in cells.nth(idx).get_attribute('aria-label')
  cells.nth(idx).click(button='right');assert '未揭开' in cells.nth(idx).get_attribute('aria-label')
  page.locator('#hint').click();assert page.locator('#hintText').inner_text()
  page.locator('#new').click();assert page.locator('#board .open').count()==0
  page.locator('#level').select_option('2');assert cells.count()==144
  cells.nth(0).click();assert '已揭开 0' in cells.nth(0).get_attribute('aria-label')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'mode/flag/reopen, invalid level clears, first-click safe, hint, no errors/network/overflow')
 b.close()
