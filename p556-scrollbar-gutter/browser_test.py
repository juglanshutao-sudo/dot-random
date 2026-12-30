import os,pathlib,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'],ignore_default_args=['--hide-scrollbars'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for style in ['native','custom']:
   page.locator('#style').select_option(style)
   for n in [2,12]:
    page.locator('#amount').select_option(str(n));rows=page.evaluate('rows');thickness=page.evaluate('reference')
    for a in rows:
     g=(thickness if n==12 else 0) if a['mode']=='auto' else thickness*(2 if a['mode']=='stable both-edges' else 1)
     assert a['gutter']==g and a['content']==a['client'] and a['left']==(thickness if a['mode']=='stable both-edges' else 0) and (a['scrollHeight']>a['clientHeight'])==(n==12),(a,thickness,n,style)
     cases.append({'viewport':width,'style':style,'n':n,'reference':thickness,'actual':a})
   page.locator('#amount').select_option('12');page.locator('#c1 .scroller').evaluate('e=>e.scrollTop=36');assert page.locator('#c1 .scroller').evaluate('e=>e.scrollTop')==36
  page.locator('#style').select_option('custom');page.locator('#amount').select_option('2');assert page.evaluate('rows[2].gutter===2*reference')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  page.screenshot(path=str(root/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('24 actual native scrollbar gutter geometries, scroll operation and real dual viewport PASS')
