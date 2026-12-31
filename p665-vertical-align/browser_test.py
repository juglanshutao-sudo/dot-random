import os,pathlib,json,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for mode,h,font,a in itertools.product(['empty','text','hidden'],[24,48],[16,20,24],['baseline','8px','-8px','top','bottom']):
   r=page.evaluate("""v=>{for(let [id,x] of Object.entries(v))document.getElementById(id).value=x;update();return record}""",dict(mode=mode,height=h,font=font,align=a));assert r['bottom']-r['top']==h and r['css']==a
   chosen=r['inner'] if mode=='text' else r['bottom'];assert r['chosen']==chosen
   if a in ['baseline','8px','-8px']:assert abs(r['base']-chosen-({'baseline':0,'8px':8,'-8px':-8}[a]))<.04,(r,a)
   elif a=='top':assert abs(r['top'])<.04,(r,a)
   else:assert abs(r['bottom']-r['lineHeight'])<.04,(r,a)
   cases.append({'viewport':w,'actual':r})
  page.locator('#mode').select_option(value='text');page.locator('#height').select_option(value='48');page.locator('#font').select_option(value='20');page.locator('#align').select_option(value='baseline');assert abs(page.evaluate('record.shift'))<.04
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('180 native inline-block baseline alignment and line-edge geometries, dual widths PASS')
