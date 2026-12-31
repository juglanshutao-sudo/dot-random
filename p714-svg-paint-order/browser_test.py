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
colors=[[(239,101,74),(33,79,153)],[(255,211,91),(19,123,120)]]
points=[(96,56),(58,56),(52,56),(20,56)]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  page.evaluate("probe.style.cssText='position:fixed;top:0;left:0;margin:0;z-index:9999;box-shadow:none'")
  for order,sw,palette in itertools.product(['normal','fill stroke','stroke fill'],[8,12],range(2)):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(order=order,sw=sw,palette=palette))
   png=page.locator('#probe').screenshot();img=Image.open(io.BytesIO(png)).convert('RGB');actual=[img.getpixel(pt) for pt in points];f,s=colors[palette];expected=[f,f if order=='stroke fill' else s,s,(255,255,255)]
   assert actual==expected,(order,sw,palette,actual,expected)
   cases.append(dict(viewport=w,order=order,strokeWidth=sw,palette=palette,actual=a,points=points,pixels=actual,expected=expected,png_sha256=hashlib.sha256(png).hexdigest(),rgb_hex=img.tobytes().hex()))
   if order=='stroke fill':
    try:assert actual[1]==s
    except AssertionError:negative.append(dict(assumption='stroke always visible inside',actual=actual))
    else:raise AssertionError('V0 unexpectedly passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#order').select_option('stroke fill');page.locator('#sw').select_option('12');assert page.evaluate("read().order")=='stroke';assert not errors
  check(page,w);page.close()
 save(b);b.close()
assert len(negative)==8
print(len(cases),'paint-order native pixel observations PASS')
