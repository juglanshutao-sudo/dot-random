import os,pathlib
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);page.goto((root/'index.html').as_uri());err=[]
  page.on('pageerror',lambda e:err.append(str(e)))
  for c in [[0,0,1,1],[.25,.1,.25,1],[1,-3,0,3],[0,3,0,-3],[1,3,1,-3]]:
   for x in [0,.001,.05,.25,.5,.9,.999,1]:
    delta=page.evaluate('([c,x])=>Math.abs(Model.solve(c,x)-native(c,x))',[c,x]);assert delta<.002,(c,x,delta)
  page.locator('#x1').fill('2');assert page.locator('#out').is_hidden()
  page.locator('#x1').fill('.2');page.locator('#y1').fill('2');assert page.locator('#out').is_visible()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 b.close()
print('80 native animation comparison samples; invalid and dual width PASS')
