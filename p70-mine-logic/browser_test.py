import os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':840});err=[];x.on('pageerror',lambda e:err.append(str(e)));x.goto((p/'index.html').as_uri())
 x.locator('[data-i="0"]').click();assert x.evaluate('board[0]===0 && state[0]===1')
 x.locator('#hint').click();assert x.locator('#hintText').inner_text();x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 for _ in range(30):
  h=x.evaluate('hint(board,state,n)')
  if not h:break
  x.locator('#hint').click();x.locator('#'+h['mode']).click()
  for i in h['targets']:
   if x.evaluate(f'state[{i}]===0'):x.locator(f'[data-i="{i}"]').click()
   if x.evaluate('!!outcome'):break
  if x.evaluate('!!outcome'):break
 assert not x.evaluate("outcome.startsWith('失败')")
 x.locator('#new').click();x.locator('#open').click();x.locator('[data-i="0"]').click();mine=x.evaluate('board.indexOf(-1)')
 x.locator('#flag').click();x.locator(f'[data-i="{mine}"]').click();assert x.evaluate(f'state[{mine}]===2')
 x.locator(f'[data-i="{mine}"]').click();x.locator('#open').click();x.locator(f'[data-i="{mine}"]').click();assert '失败' in x.locator('#status').inner_text()
 x.locator('#seed').fill('');x.locator('#level').select_option('2');assert x.locator('#board button').count()==0;assert '整数种子' in x.locator('#status').inner_text();x.locator('#flag').click();assert x.locator('#board button').count()==0;x.locator('#seed').fill('0');x.locator('#new').click();assert x.locator('#board button').count()==144;assert '种子 0' in x.locator('#status').inner_text();x.locator('#open').click();x.set_viewport_size({'width':390,'height':844});x.locator('[data-i="0"]').click();assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err,err;b.close()
 print('PASS first-click safe, local deductions, flag toggling, mine loss, mobile')
