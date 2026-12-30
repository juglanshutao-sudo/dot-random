import os,pathlib
from playwright.sync_api import sync_playwright
P=(pathlib.Path(__file__).resolve().parents[4]/'p420-bilayer-curvature')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':850},offline=True);page.goto((P/'index.html').as_uri())
  errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
  for vals in [[200,70,1,1,12,23,100,1],[1,500,.01,100,-100,100,200,.01],[500,1,100,.01,100,-100,-200,100],[100,100,1,1,5,5,100,2],[100,100,1,2,-7,-7,0,1]]:
   for id,v in zip(['E1','E2','t1','t2','a1','a2','T','b'],vals):page.locator('#'+id).fill(str(v))
   assert page.locator('#stats').inner_text().strip()==''
   page.locator('#solve').click()
   assert len(page.locator('#table tr').all())==2
   assert '已计算' in page.locator('#status').inner_text() or '零热' in page.locator('#status').inner_text()
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert page.evaluate('[...document.querySelectorAll("#diagram path")].every(el=>{let b=el.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=780&&b.y+b.height<=300})')
  page.locator('#t1').fill('0');page.locator('#solve').click();assert page.locator('#stats').inner_text().strip()==''
  page.locator('#reset').click();assert len(page.locator('#table tr').all())==2 and not errs
  page.screenshot(path=str(pathlib.Path(__file__).parent/f'P420-{w}.png'),full_page=True);page.close()
 b.close()
print('PASS real offline Chrome 10 UI cases and invalid/reset, 1440/320')
