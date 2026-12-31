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
red=(216,71,56);green=(122,201,166);white=(255,255,255);inset={'border-box':0,'padding-box':8,'content-box':24}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate("document.body.style.background='white';document.querySelector('main').style.visibility='hidden';probe.style.cssText='position:fixed;left:0;top:0;margin:0;visibility:visible;outline:none;z-index:9999'")
  for origin,clip,size in itertools.product(inset,inset,['50 34','116 68']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(origin=origin,clip=clip,size=size))
   assert a['outer']=={'w':148,'h':108} and a['content']=={'w':100,'h':60} and a['border']==8 and a['padding']==16
   x0=inset[origin];c=inset[clip];ww,hh=map(int,size.split());png=page.locator('#probe').screenshot();im=Image.open(io.BytesIO(png)).convert('RGB');mismatch=0;count={str(k):0 for k in [red,green,white]}
   for y in range(im.height):
    for x in range(im.width):
     want=white if not(c<=x<148-c and c<=y<108-c) else red if x0<=x<x0+ww and x0<=y<x0+hh else green
     px=im.getpixel((x,y));mismatch+=int(px!=want);count[str(px)]=count.get(str(px),0)+1
   assert mismatch==0,(a,mismatch,count)
   cases.append(dict(viewport=w,actual=a,pixelCounts=count,originInset=x0,clipInset=c,width=im.width,height=im.height,rgb_hex=im.tobytes().hex(),png_sha256=hashlib.sha256(png).hexdigest()))
   if origin=='content-box' and clip=='border-box' and size=='50 34':
    try:assert im.getpixel((1,1))==red
    except AssertionError:negative.append(dict(assumption='clip also defines positioning',actual=a,pixel=im.getpixel((1,1))))
    else:raise AssertionError('V0 passed')
  page.evaluate("document.body.style.background='';document.querySelector('main').style.visibility='';probe.removeAttribute('style')");page.locator('#origin').select_option('padding-box');page.locator('#clip').select_option('content-box');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native background positioning and full pixel clip states PASS')
