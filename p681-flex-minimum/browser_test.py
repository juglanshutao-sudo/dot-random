import os,pathlib,json,itertools
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':820},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((r/'index.html').as_uri())
  for w,n,m,o in itertools.product([96,160,224],[8,24,40],['auto','0'],['visible','clip','hidden','auto']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))document.getElementById(k).value=val;update();return record}""",dict(w=w,n=n,min=m,overflow=o));assert abs(a['actual']-a['expected'])<.04,a;cases.append({'viewport':width,'actual':a})
  page.locator('#w').select_option('160');page.locator('#n').select_option('24');page.locator('#min').select_option('auto');page.locator('#overflow').select_option('visible');assert page.evaluate('record.actual>100');assert not err and page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(r/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 (r/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases}));b.close()
print(len(cases),'native flex geometries PASS')
