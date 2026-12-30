import os,pathlib,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;rec=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':850},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for n in [2,3,4]:
   for gap in [0,8,16]:
    page.locator('#n').select_option(str(n));page.locator('#g').select_option(str(gap));rows=page.evaluate('records');
    for flat,r in zip([False,True],rows):
     col=(r['width']-(n-1)*gap)/n
     def cell(i):return [(i%n)*(col+gap),(i//n)*(40+gap),col,40]
     expected=[cell(i) for i in range(5)] if flat else [cell(0),*[[cell(1)[0],i*16,col,16] for i in range(3)],cell(2)]
     assert r['wrapper']==(0 if flat else 1) and r['domCount']==3
     assert all(abs(a-b)<.10 for rr,ee in zip(r['items'],expected) for a,b in zip(rr,ee)),(w,n,gap,flat,r,expected)
     rec.append({'viewport':w,'n':n,'gap':gap,'flat':flat,'actual':r})
  page.locator('#n').select_option('3');page.locator('#g').select_option('8');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':rec},indent=2));b.close()
print('36 actual grid placements and wrapper box counts; same DOM count, dual viewport PASS')
