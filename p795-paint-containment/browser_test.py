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
red=(224,68,56);gray=(190,203,203);white=(255,255,255)
pts=[(110,45),(125,45),(85,25)]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  page.evaluate("probe.style.cssText='position:fixed;top:0;left:0;margin:0;z-index:9999;outline:none';document.querySelectorAll('.dot').forEach(e=>e.style.display='none')")
  for contain,over,pos in itertools.product(['none','paint'],['visible','hidden'],['absolute','fixed']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(contain=contain,over=over,pos=pos))
   fixed_outer=pos=='fixed' and contain=='none';x,y=(65,15) if fixed_outer else (105,35)
   assert abs(a['child']['x']-x)<.1 and abs(a['child']['y']-y)<.1,(a,x,y)
   clipping=contain=='paint' or over=='hidden' and not fixed_outer
   expected=[];ids=[]
   for xx,yy in pts:
    inside_parent=40<=xx<120 and 20<=yy<85;inside_child=x<=xx<x+70 and y<=yy<y+36
    drawn=inside_child and (not clipping or inside_parent)
    expected.append(red if drawn else gray if inside_parent else white);ids.append('child' if drawn else 'parent' if inside_parent else 'probe')
   actual=[z['target'] for z in a['hits']];png=page.locator('#probe').screenshot();im=Image.open(io.BytesIO(png)).convert('RGB');pixels=[im.getpixel(pt) for pt in pts]
   assert pixels==expected and actual==ids,(a,pixels,expected,actual,ids)
   cases.append(dict(viewport=w,actual=a,points=pts,pixels=pixels,expectedPixels=expected,expectedHits=ids,width=im.width,height=im.height,rgb_hex=im.tobytes().hex(),png_sha256=hashlib.sha256(png).hexdigest()))
   if contain=='none' and over=='hidden' and pos=='fixed':
    try:assert pixels[1]!=red
    except AssertionError:negative.append(dict(assumption='overflow hidden clips all descendants',actual=a,pixels=pixels))
    else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style');document.querySelectorAll('.dot').forEach(e=>e.style.display='')")
  page.locator('#contain').select_option('paint');page.locator('#over').select_option('visible');page.locator('#pos').select_option('fixed');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native containment position, hit and pixels PASS')
