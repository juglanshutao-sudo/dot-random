import os,pathlib,json,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for t,l in itertools.product(['AXIS','AXIS-7'],[40,80,120,180]):
   page.locator('#txt').select_option(t);page.locator('#len').select_option(str(l));r=page.evaluate('records');n=r[0]['span'];assert len(r[0]['chars'])==len(t)
   for a in r[1:]:
    assert abs(a['span']-l)<.15,(a,l)
    for i,(orig,actual) in enumerate(zip(r[0]['chars'],a['chars'])):
     xs=[orig['a'][0]-90,orig['b'][0]-90]
     expect=[90+v+i*(l-n)/(len(t)-1) for v in xs] if a['id']=='spacing' else [90+v*l/n for v in xs]
     assert abs(actual['a'][0]-expect[0])<.15 and abs(actual['b'][0]-expect[1])<.15,(a,i,actual,expect)
   cases.append({'viewport':w,'t':t,'len':l,'actual':r})
  page.locator('#txt').select_option('AXIS-7');page.locator('#len').select_option('120');assert page.locator('#rows tr').count()==18
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('16 actual SVG textLength triplets (48 native text geometries), char advance reference and dual width PASS')
