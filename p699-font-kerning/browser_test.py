import json,pathlib,itertools,os
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':920},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((r/'index.html').as_uri())
  cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');doc=cdp.send('DOM.getDocument')['root']['nodeId'];nodes={k:cdp.send('DOM.querySelector',{'nodeId':doc,'selector':'#'+k})['nodeId'] for k in ['normal','none','auto']}
  for font,size,text in itertools.product(['serif','sans-serif','monospace'],[12,24,48],range(12)):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))document.getElementById(k).value=val;update();return record}""",dict(font=font,size=size,text=text));fonts={k:cdp.send('CSS.getPlatformFontsForNode',{'nodeId':n})['fonts'] for k,n in nodes.items()};assert all(fonts.values()) and all(v['css']==k and abs(v['width']-v['range'])<.04 for k,v in a['measure'].items()),a;cases.append(dict(viewport=width,actual=a,fonts=fonts))
  page.locator('#font').select_option('serif');page.locator('#size').select_option('48');page.locator('#text').select_option('0');assert page.evaluate('record.text')=='AV';assert not err and page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(r/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 (r/'evidence/raw.json').write_text(json.dumps(dict(browser=b.version,cases=cases)));b.close()
print(len(cases),'actual kerning runs and CDP platform font records PASS')
