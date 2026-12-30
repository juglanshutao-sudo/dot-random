import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  page=b.new_page(viewport={'width':w,'height':900});err=[];page.on('pageerror',lambda e:err.append(str(e)));page.route('http**/*',lambda r:r.abort());page.goto(Path('index.html').resolve().as_uri())
  page.select_option('#size','2')
  for e in ['0,1','1,0','2,1','0,3','1,4','2,3','1,2']:page.locator(f'[data-edge="{e}"]').click()
  assert page.locator('.box.p1').count()==2
  assert '玩家1行动' in page.locator('#status').inner_text()
  page.click('#undo');assert page.locator('.box.p1').count()==0
  page.locator('[data-edge="1,2"]').click()
  for n in [2,3,4]:
   if n!=2:page.select_option('#size',str(n))
   while page.locator('.edge:enabled').count():page.locator('.edge:enabled').first.click()
   assert page.locator('.box.p1,.box.p2').count()==n*n and '终局' in page.locator('#status').inner_text()
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   page.click('#undo');assert '终局' not in page.locator('#status').inner_text()
  assert not err,err
  page.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);page.close();print(w,'double capture, undo, 3 board sizes endgame passed')
 b.close()
