import os,pathlib,json,itertools
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((r/'index.html').as_uri())
  for h,i,pct in itertools.product(['auto','160','200'],[20,32,40],[0,10,25]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))document.getElementById(k).value=val;update();return record}""",dict(h=h,item=i,pct=pct))
   for k,o in a['out'].items():assert abs(o['height']-o['expected']['height'])<.04 and all(abs(x-o['expected']['gap'])<.04 for x in o['gaps']),(a,k)
   cases.append(dict(viewport=width,actual=a))
  page.locator('#h').select_option('auto');page.locator('#item').select_option('32');page.locator('#pct').select_option('25');assert page.evaluate('record.out.grid.gaps[0]===24&&record.out.flex.gaps[0]===0');assert not err and page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(r/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 (r/'evidence/geometry.json').write_text(json.dumps(dict(browser=b.version,cases=cases)));b.close()
print(len(cases)*2,'actual native grid/flex states PASS')
