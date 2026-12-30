import os,pathlib,json,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for f,h,d in itertools.product([48,96,144],[0,24,168],['left','right']):
   page.locator('#f').select_option(str(f));page.locator('#h').select_option(str(h));page.locator('#dir').select_option(d)
   for r in page.evaluate('records'):
    a=max(f,h) if r['id']=='root' else h;expect_x=0 if d=='left' else r['parentWidth']-80
    assert r['parent']==a and r['nextY']==a and r['floatBottom']==f and r['overflow']==max(0,f-a) and r['floatX']==expect_x,(r,a)
    cases.append({'viewport':w,'actual':r})
  page.locator('#f').select_option('144');page.locator('#h').select_option('24');page.locator('#dir').select_option('left');assert page.evaluate('records[0].overflow===120&&records[1].overflow===0')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('72 actual native flow-root/block float heights and sibling position, dual widths PASS')
