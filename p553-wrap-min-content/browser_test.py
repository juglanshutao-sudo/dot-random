import os,pathlib,json,math
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for v in [1440,320]:
  page=b.new_page(viewport={'width':v,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for n in [8,16,28]:
   for w in [120,180,240]:
    page.locator('#n').select_option(str(n));page.locator('#w').select_option(str(w));rows=page.evaluate('records')
    for r in rows:
     m=r['mode'];emin=r['one'] if m=='anywhere' else r['full'];et=max(emin,w-56)
     assert abs(r['min']-emin)<.03 and abs(r['track']-et)<.03 and abs(r['sideX']-et-8)<.03 and r['gridWidth']==w,(r,emin,et)
     lines=1 if m=='normal' else math.ceil(n/max(1,math.floor(w/r['one']+1e-6)))
     assert r['fixedHeight']==24*lines,(r,lines)
     cases.append({'viewport':v,'actual':r})
  page.locator('#n').select_option('28');page.locator('#w').select_option('120');assert page.evaluate('records[2].track<records[1].track&&records[2].fixedHeight===records[1].fixedHeight')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if v==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('54 native min-content/grid/fixed-width wrap measurements, dual viewport PASS')
