import os,pathlib,json,itertools,io,gzip,hashlib
from PIL import Image
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).resolve().parent;cases=[];negative=[]
def save(b):
 raw=json.dumps(dict(browser=b.version,cases=cases,negative=negative),ensure_ascii=False).encode()
 (r/'evidence/raw.json.gz').write_bytes(gzip.compress(raw));(r/'evidence/raw.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
def check(page,w,extra=''):
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 page.screenshot(path=str(r/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  # Fixed viewport placement ensures every elementFromPoint coordinate is visible.
  page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999'")
  for pe,fill,stroke,vis in itertools.product(['visiblePainted','fill','stroke','all'],['none','color'],['none','color'],['visible','hidden']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(pe=pe,fill=fill,stroke=stroke,vis=vis))
   center=pe in ['fill','all'] or (pe=='visiblePainted' and vis=='visible' and fill=='color')
   edge=pe in ['stroke','all'] or (pe=='visiblePainted' and vis=='visible' and stroke=='color')
   expected=['shape' if v else 'bg' for v in [center,edge,False]];actual=[v['target'] for v in a['points']]
   assert actual==expected,(a,expected)
   clicks=[]
   for pt,t in zip([(120,60),(58,60),(20,60)],expected):
    page.mouse.click(*pt);c=page.evaluate('read().lastClick');assert c['id']==t,(a,pt,c,t);clicks.append(c)
   cases.append(dict(viewport=w,actual=a,expected=expected,clicks=clicks))
   if pe=='fill' and fill=='none' and vis=='visible' and stroke=='none':
    try:assert actual[0]=='bg'
    except AssertionError:negative.append(dict(assumption='no paint means no hit',actual=a))
    else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#pe').select_option('fill');page.locator('#fill').select_option('none');page.locator('#stroke').select_option('color');page.locator('#vis').select_option('visible');assert not errors
  check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native SVG hit tests and',3*len(cases),'real pointer clicks PASS')
