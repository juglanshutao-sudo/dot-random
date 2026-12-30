import os,pathlib,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  def check(step,ids):
   page.wait_for_function('ids=>M.ids.filter(id=>document.getElementById(id).open).join()===ids.join()',arg=ids,timeout=5000)
   page.wait_for_function("()=>document.getElementById('status').textContent.includes('实际 open: '+M.ids.filter(id=>document.getElementById(id).open).join(', '))")
   cases.append({'viewport':w,'step':step,'native':page.evaluate('read()'),'logs':page.evaluate('logs')})
  check('initial',[])
  page.keyboard.press('Tab');assert page.evaluate("document.activeElement.parentElement.id")=='A1';page.keyboard.press('Enter');check('Enter A1',['A1'])
  page.keyboard.press('Tab');assert page.evaluate("document.activeElement.parentElement.id")=='A2';page.keyboard.press('Space');check('Space A2',['A1','A2'])
  page.locator('#A3 summary').click();check('pointer A3',['A1','A2','A3'])
  page.locator('#B1 summary').click();check('pointer B1',['A1','A2','A3','B1'])
  page.locator('#B2 summary').focus();page.keyboard.press('Enter');check('Enter B2',['A1','A2','A3','B2'])
  page.locator('#C1 summary').click();check('pointer C1',['A1','A2','A3','B2','C1'])
  page.locator('#C2 summary').focus();page.keyboard.press('Space');check('Space C2',['A1','A2','A3','B2','C2'])
  page.locator('#B3 summary').click();check('pointer B3',['A1','A2','A3','B3','C2'])
  page.locator('#B3 summary').click();check('close B3',['A1','A2','A3','C2'])
  page.locator('#B1 summary').click();check('reopen B1',['A1','A2','A3','B1','C2'])
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
  page.locator('#reset').click();check('reset',[]);page.wait_for_timeout(70);page.locator('#clear').click();assert page.locator('#events tr').count()==0
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth&&logs.length<=16') and not err;page.close()
 (root/'evidence/events.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('24 actual native disclosure states, keyboard/pointer, independent and named exclusive groups, dual width PASS')
