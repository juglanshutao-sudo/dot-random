import os,pathlib,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':850},offline=True);page.goto((root/'index.html').as_uri());errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  for a,l,s in itertools.product([15,25,35,60,90,120,165],[1,2.3,4,10],[4,20,30]):
   got=page.evaluate('([a,l,w])=>{let r=Model.calc(a,l,w);return [nativeTest(r,w,l),r.effective,r.ratio]}',[a,l,s]);assert got[0]==(got[1]=='miter'),(a,l,s,got)
  page.locator('#angle').fill('0');assert page.locator('#out').is_hidden()
  page.locator('#angle').fill('25');page.locator('#limit').fill('3');assert page.locator('#out').is_visible()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 b.close()
print('168 native point-in-stroke comparisons; dual width PASS')
