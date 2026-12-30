import os,pathlib,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri());page.wait_for_selector('#table tr:nth-child(36)')
  for a in page.evaluate('rows'):
   s=a['s'];o={'start':0,'center':.5,'end':1}[a['o']];z=a['mode']=='zoom';r=[0 if z else (1-s)*80*o,0 if z else (1-s)*50*o,80*s,50*s];foot=[80*s+48,max(50*s,30)] if z else [128,50];sib=80*s+8 if z else 88
   assert all(abs(x-y)<.05 for x,y in zip(a['rect'],r)) and all(abs(x-y)<.05 for x,y in zip(a['footprint'],foot)) and abs(a['siblingX']-sib)<.05 and a['offset']==[80,50],(a,r,foot,sib)
   cases.append({'viewport':w,'actual':a})
  page.locator('#scale').select_option('2');page.locator('#origin').select_option('end');assert page.evaluate('current[0].rect[0]')==-80 and page.evaluate('current[1].siblingX')==168
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('72 actual zoom/transform geometry and independent analytical reference, dual viewport PASS')
