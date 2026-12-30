import os,pathlib,json,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for v in [1440,320]:
  page=b.new_page(viewport={'width':v,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for l,w,a in itertools.product(['flex','grid'],[80,140,220],['center','end']):
   page.locator('#layout').select_option(l);page.locator('#w').select_option(str(w));page.locator('#align').select_option(a)
   for r in page.evaluate('records'):
    x=0 if r['mode']=='safe' and w>140 else (140-w)/(2 if a=='center' else 1)
    assert r['width']==w and r['x']==x and r['startClip']==max(0,-x) and r['endClip']==max(0,x+w-140) and r['css']==r['mode']+' '+a,(r,x)
    cases.append({'viewport':v,'actual':r})
  page.locator('#layout').select_option('grid');page.locator('#w').select_option('220');page.locator('#align').select_option('center');assert page.evaluate('records[0].x===0&&records[1].x===-40')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if v==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('48 native safe/unsafe flex/grid alignment rectangles, real clip geometry and dual widths PASS')
