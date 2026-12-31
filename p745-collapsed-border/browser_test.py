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
red=(223,67,56);blue=(33,102,167);white=(255,255,255)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  page.evaluate("probe.style.cssText='position:fixed;left:0;top:0;z-index:9999'")
  for mode,l,rr,style in itertools.product(['collapse','separate'],[4,8],[4,8],['solid','hidden']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(mode=mode,left=l,right=rr,style=style))
   left=a['left'];right=a['right'];y=int(left['y']+left['h']/4)
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
   if mode=='collapse':
    pts=[(int(left['right']),y)];expected=[white if style=='hidden' else red if l>=rr else blue]
    assert abs(a['gap'])<.1
   else:
    pts=[(int((left['right']+right['x'])/2),y),(int(right['x']+rr/2),y)]
    expected=[white,blue];assert abs(a['gap']-6)<.1
    if style=='solid':pts.append((int(left['right']-l/2),y));expected.append(red)
   pixels=[im.getpixel(pt) for pt in pts];assert pixels==expected,(a,pts,pixels,expected)
   cases.append(dict(viewport=w,actual=a,mode=mode,leftWidth=l,rightWidth=rr,style=style,points=pts,pixels=pixels,expected=expected,width=im.width,height=im.height,rgb_hex=im.tobytes().hex()))
   if mode=='collapse' and style=='solid' and l<rr:
    try:assert pixels[0]==red
    except AssertionError:negative.append(dict(assumption='left always wins',actual=pixels))
    else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#mode').select_option('collapse');page.locator('#left').select_option('8');page.locator('#right').select_option('4');page.locator('#style').select_option('solid');assert not errors
  check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native border conflict pixel observations PASS')
