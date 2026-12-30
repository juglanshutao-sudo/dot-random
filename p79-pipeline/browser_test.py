import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda error:errors.append(str(error)));pg.goto(Path('index.html').resolve().as_uri())
  assert '无转发：11拍' in pg.locator('#compare').inner_text()
  pg.locator('#next').click();assert '第 2 / 7' in pg.locator('#summary').inner_text()
  pg.locator('#cycle').fill('7');assert 'R5: 2' in pg.locator('#regs').inner_text()
  pg.locator('#forward').uncheck();assert pg.locator('.stall').count()==4
  pg.locator('#cycle').fill('11');assert 'R5: 2' in pg.locator('#regs').inner_text()
  pg.locator('#program').fill('JMP R0');pg.locator('#run').click();assert '无效' in pg.locator('#err').inner_text()
  pg.locator('#program').fill('ADD R1 R2 R3\nADD R4 R1 R2\nSUB R5 R4 R1');pg.locator('#run').click();pg.locator('#cycle').fill('5')
  assert not errors,errors;assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
