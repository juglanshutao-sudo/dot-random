import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  page=b.new_page(viewport={'width':w,'height':900});err=[];page.on('pageerror',lambda e:err.append(str(e)));page.route('http**/*',lambda r:r.abort());page.goto(Path('index.html').resolve().as_uri())
  def click(i):page.locator(f'[data-cell="{i}"]').click()
  for i in [0,3,1,4,2]:click(i)
  assert '玩家1胜' in page.locator('#status').inner_text()
  page.click('#undo');assert '玩家1 · 放棋' in page.locator('#status').inner_text()
  page.click('#reset')
  for i in [0,1,2,3,4,8]:click(i)
  assert '移棋' in page.locator('#status').inner_text()
  click(2); click(6);assert page.locator('[data-cell="2"]').get_attribute('class').startswith('p1')
  for i,j in [(2,5),(3,6),(5,2),(6,3)]*2:click(i);click(j)
  assert '三次重复和局' in page.locator('#status').inner_text()
  page.click('#undo');assert '移棋' in page.locator('#status').inner_text()
  click(6);click(3);assert '三次重复和局' in page.locator('#status').inner_text()
  assert not err and page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.click('#undo');click(6);page.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);page.close();print(w,'three-in-row, illegal jump, repeat twice+undo, reset passed')
 b.close()
