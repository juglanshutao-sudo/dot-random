import os,pathlib,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;records=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri());page.wait_for_selector('#table tr:nth-child(36)');r=page.evaluate('rows')
  for a in r:
   ew,eh=(a['pw'],a['ph']) if a['cont'] else (a['w'],a['h']);out=[ew,eh] if a['layout']=='block' else [ew+58,max(eh,30)]
   assert a['item']==[ew,eh] and a['outer']==out and a['child']==[a['w'],a['h']],a
   records.append({'viewport':width,'actual':a})
  page.locator('#layout').select_option('grid');page.locator('#child').select_option('180,110');page.locator('#placeholder').select_option('80,40')
  assert page.evaluate('current[1].item')==[80,40] and '80 × 40' in page.locator('#containedResult').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  page.screenshot(path=str(root/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':records},indent=2));b.close()
print('72 native containment block/grid measurements and analytical bounds, dual viewport PASS')
