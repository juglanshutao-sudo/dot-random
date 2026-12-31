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
import math
def matrix(type,v):
 if type=='matrix':return [[0,0,1],[0,1,0],[1,0,0]]
 if type=='saturate':
  s=float(v);return [[.213+.787*s,.715-.715*s,.072-.072*s],[.213-.213*s,.715+.285*s,.072-.072*s],[.213-.213*s,.715-.715*s,.072+.928*s]]
 t=math.radians(float(v));c=math.cos(t);s=math.sin(t)
 return [[.213+.787*c-.213*s,.715-.715*c-.715*s,.072-.072*c+.928*s],[.213-.213*c+.143*s,.715+.285*c+.140*s,.072-.072*c-.283*s],[.213-.213*c-.787*s,.715-.715*c+.715*s,.072+.928*c+.072*s]]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate("probe.style.cssText='position:fixed;top:0;left:0;margin:0;z-index:9999'")
  for (typ,val),pal in itertools.product([('saturate','0'),('saturate','0.5'),('saturate','1'),('hueRotate','0'),('hueRotate','90'),('hueRotate','180'),('matrix','swap')],range(2)):
   a=page.evaluate("""v=>{$('type').value=v.typ;options();$('param').value=v.val;$('pal').value=v.pal;update();return read()}""",dict(typ=typ,val=val,pal=pal))
   png=page.locator('#probe').screenshot();im=Image.open(io.BytesIO(png)).convert('RGB');src=im.getpixel((60,50));actual=im.getpixel((180,50));assert list(src)==a['source']
   mat=matrix(typ,val);expected=[round(max(0,min(255,sum(x*y for x,y in zip(row,src))))) for row in mat];assert max(abs(x-y) for x,y in zip(actual,expected))<=2,(a,actual,expected)
   cases.append(dict(viewport=w,type=typ,param=val,palette=pal,actual=a,sourcePixel=src,outputPixel=actual,expectedRGB=expected,coefficients=mat,width=im.width,height=im.height,rgb_hex=im.tobytes().hex(),png_sha256=hashlib.sha256(png).hexdigest()))
   if typ=='saturate' and val=='0':
    try:assert actual==src
    except AssertionError:negative.append(dict(assumption='saturate zero unchanged',source=src,output=actual))
    else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#type').select_option('hueRotate');page.locator('#param').select_option('90');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==4
print(len(cases),'native SVG color matrix calibrated pixel cases PASS')
