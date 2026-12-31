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
red=(224,68,56);gray=(190,203,203);white=(255,255,255);teal=(137,207,192);pts=[(30,24),(30,45)]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999;outline:none'")
  for mode,size in itertools.product(['visible','content-hidden','visibility-hidden'],['auto','70px']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(mode=mode,size=size))
   h=70 if size=='70px' else 12 if mode=='content-hidden' else 52
   assert abs(a['parent']['h']-h)<.1 and abs(a['follow']['y']-(14+h+4))<.1,(a,h)
   pixels=[red,red] if mode=='visible' else [gray,gray if size=='70px' else teal] if mode=='content-hidden' else [white,white]
   ids=['child','child'] if mode=='visible' else ['parent','parent' if size=='70px' else 'follow'] if mode=='content-hidden' else ['probe','probe']
   png=page.locator('#probe').screenshot();im=Image.open(io.BytesIO(png)).convert('RGB');actual=[im.getpixel(pt) for pt in pts];assert actual==pixels and [h['target'] for h in a['hits']]==ids,(a,pixels,actual,ids)
   cases.append(dict(viewport=w,actual=a,points=pts,pixels=actual,expectedPixels=pixels,expectedHits=ids,width=im.width,height=im.height,rgb_hex=im.tobytes().hex()))
   if mode=='content-hidden' and size=='auto':
    try:assert a['parent']['h']==52
    except AssertionError:negative.append(dict(assumption='content visibility retains auto layout size',actual=a))
    else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#mode').select_option('content-hidden');page.locator('#size').select_option('70px');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native content visibility layout, hit and pixel states PASS')
