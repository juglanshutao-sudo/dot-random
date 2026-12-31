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
red=(213,76,62);white=(255,255,255)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999;outline:none'")
  for contain,pp,cp in itertools.product(['none','layout'],['static','relative'],['absolute','fixed']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(contain=contain,parentPos=pp,childPos=cp))
   relative=contain=='layout' or pp=='relative' and cp=='absolute';x,y=(120,30) if relative else (80,10)
   assert a['parent']==dict(x=40,y=20,w=100,h=64) and a['child']==dict(x=x,y=y,w=60,h=34),(a,x,y)
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');pt=(x+50,y+5);px=im.getpixel(pt);assert px==red
   # x=170 exceeds parent right=140 when layout/relative child uses parent CB.
   cases.append(dict(viewport=w,actual=a,expectedChild=[x,y],point=pt,pixel=px,expectedPixel=red,width=im.width,height=im.height,rgb_hex=im.tobytes().hex()))
   if contain=='layout' and cp=='fixed' and pp=='static':
    try:assert a['child']['x']==80
    except AssertionError:negative.append(dict(assumption='fixed ignores layout containment',actual=a))
    else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#contain').select_option('layout');page.locator('#childPos').select_option('fixed');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native layout containment positioning and unclipped pixels PASS')
