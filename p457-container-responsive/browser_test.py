import os,pathlib,itertools,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 records=[]
 for w in [1440,320,699,700,1099,1100]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri())
  for a,c in itertools.product([160,359,360,519,520,680],repeat=2):
   r=page.evaluate('([a,b])=>setWidths(a,b)',[a,c]);assert r['viewport']==w
   for i,(width,mode) in enumerate([(a,'cq'),(a,'mq'),(c,'cq'),(c,'mq')]):
    z=r['results'][i];n=(3 if width>=520 else 2 if width>=360 else 1) if mode=='cq' else (3 if w>=1100 else 2 if w>=700 else 1);assert z['columns']==n and abs(z['width']-width)<.01
    cw=(width-(n-1)*8)/n
    for j,k in enumerate(z['coords']):assert abs(k['w']-cw)<.04 and abs(k['x']-(j%n)*(cw+8))<.06 and abs(k['y']-(j//n)*70)<.01,(w,width,n,k)
   records.append({'viewport':w,'widths':[a,c],'actual':r['results']})
  page.locator('#a').fill('159');assert page.locator('#out').is_hidden();page.locator('#edges').click();assert page.locator('#out').is_visible()
  page.locator('#swap').click();assert '520.0px' in page.locator('#mA').inner_text();page.locator('#preset').click()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs,errs
  if w in [1440,320]:page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
  page.close()
 (root/'evidence/layout.json').write_text(json.dumps({'browser':b.version,'cases':records},indent=2));b.close()
print('216 width pairs over six actual viewports, 864 grid layouts and 2592 item rects vs independent formula, stale invalid and swap/no overflow PASS')
