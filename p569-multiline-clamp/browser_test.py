import os,pathlib,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for v in [1440,320]:
  page=b.new_page(viewport={'width':v,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for sample in ['en','zh','short']:
   page.locator('#'+sample).click()
   for w in [120,180,220]:
    page.locator('#w').select_option(str(w))
    for n in [1,2,3,4]:
     page.locator('#n').select_option(str(n));a,b0=page.evaluate('records');assert a['width']==b0['width']==w and b0['height']==min(a['height'],24*n) and b0['css']==str(n),(sample,w,n,a,b0)
     assert page.locator('#full').inner_text()==page.locator('#limited').inner_text()
     cases.append({'viewport':v,'sample':sample,'w':w,'n':n,'full':a,'limited':b0})
  page.locator('#text').fill('');assert page.evaluate('records.length===0') and page.locator('#rows tr').count()==0
  page.locator('#zh').click();page.locator('#w').select_option('180');page.locator('#n').select_option('2');assert page.evaluate('records[1].height===48&&records[0].height>48')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if v==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('72 native clamped/unclamped line box geometries, exact text preserved, stale clear, dual width PASS')
