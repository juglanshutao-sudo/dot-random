from pathlib import Path
import os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/workspace/shared/dot-random-browser/chromium'),args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1200,'height':880});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((ROOT/'index.html').as_uri())
 page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
 assert page.evaluate('LEVELS.every(l=>evaluateBoard(l,Object.fromEntries(l.solution.map(e=>[e,1]))).win)')
 assert page.evaluate('(()=>{let l=create({title:"test",shape:["#..","..#","..."]});let q=evaluateBoard(l,Object.fromEntries(l.solution.map(e=>[e,1])));return q.components===2&&!q.win})()')
 for i in range(5):
  page.locator('#levels button').nth(i).click()
  sol=page.evaluate('LEVELS[lev].solution')
  for e in sol:page.locator('[data-edge="'+e+'"]').click()
  assert '单条闭环' in page.locator('#status').inner_text()
  assert page.locator('#levels button').nth(i).inner_text().startswith('✓')
 page.screenshot(path=str(ROOT/'evidence/solved.png'),full_page=True)
 page.locator('#levels button').nth(0).click();page.locator('#hint').click();assert page.locator('button.hint').count()==1
 edge=page.locator('button[data-edge]').first;edge.focus();edge.press('Enter');assert page.evaluate('Object.values(states).filter(x=>x===1).length')==1
 edge.press('Enter');assert page.evaluate('Object.values(states).filter(x=>x===2).length')==1
 page.locator('#undo').click();assert page.evaluate('Object.values(states).filter(x=>x===1).length')==1
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth===innerWidth');page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True)
 assert not errors,errors
 print('PASS 5/5 original boards solved using edge controls, rejects disconnected loops, hint, keyboard state cycling, undo, 390px no page overflow, pageerror=0')
 b.close()
