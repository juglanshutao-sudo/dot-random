from pathlib import Path
import os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/workspace/shared/dot-random-browser/chromium'),args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1200,'height':880});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((ROOT/'index.html').as_uri())
 page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
 plans=page.evaluate('LEVELS.map(l=>search(l,l.initial))');assert all(x['status']=='solved' for x in plans)
 assert page.evaluate('search(LEVELS[4],LEVELS[4].initial,1).status==="limit"')
 for i,p in enumerate(plans):
  page.locator('#levels button').nth(i).click()
  for d in p['route']:page.locator('[data-dir="'+d+'"]').click()
  assert '全部箱子落位' in page.locator('#status').inner_text()
  assert int(page.locator('#moves').inner_text())==len(p['route'])
 page.screenshot(path=str(ROOT/'evidence/solved.png'),full_page=True)
 page.locator('#levels button').nth(0).click();page.locator('#hint').click();assert '向右' in page.locator('#status').inner_text()
 page.keyboard.press('ArrowRight');assert '全部箱子落位' in page.locator('#status').inner_text();page.keyboard.press('z');assert page.locator('#moves').inner_text()=='0'
 page.locator('#reset').click();assert page.locator('#fixed').inner_text()=='0/1'
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth===innerWidth');page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True)
 assert not errors,errors
 print('PASS 5/5 levels actual controls, shortest-state BFS witnesses',plans,'; timeout cap, hint, keyboard, undo/reset, 390px no page overflow; pageerror=0')
 b.close()
