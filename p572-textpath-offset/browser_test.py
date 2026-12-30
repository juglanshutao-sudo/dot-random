import os,pathlib,json,itertools,math
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for shape,d,o in itertools.product(['line','curve'],['forward','reverse'],['0%','20%','40%','60%','20','60']):
   page.locator('#shape').select_option(shape);page.locator('#dir').select_option(d);page.locator('#offset').select_option(o);r=page.evaluate('record');assert len(r['chars'])==4 and abs(r['d']-(float(o[:-1])*r['len']/100 if o.endswith('%') else float(o)))<1e-5
   for a in r['chars']:
    assert all(math.isfinite(v) for v in a['start']+a['end']+[a['rotation']])
    if shape=='line':
     e=lambda t:[300-r['d']-t if d=='reverse' else 20+r['d']+t,70]
     assert all(abs(v-x)<.15 for v,x in zip(a['start'],e(a['plainStart']))) and all(abs(v-x)<.15 for v,x in zip(a['end'],e(a['plainEnd']))),(r,a)
   if shape=='line':assert abs(r['len']-280)<.01
   cases.append({'viewport':w,'actual':r})
  page.locator('#shape').select_option('curve');page.locator('#dir').select_option('forward');page.locator('#offset').select_option('40%');assert page.locator('#rows tr').count()==4 and page.evaluate('record.off')=='40%'
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('48 native textPath states and straight-path character coordinate reference, finite curved observations, dual viewport PASS')
