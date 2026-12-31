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
color=(23,111,162)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  page.evaluate("document.body.style.background='transparent';document.querySelector('main').style.visibility='hidden';probe.style.cssText='position:fixed;left:0;top:0;margin:0;visibility:visible;background:transparent;z-index:9999'")
  for op,rad,opacity in itertools.product(['dilate','erode'],['0','2','4 2','8','22'],['1','0.5']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(op=op,radius=rad,alpha=opacity))
   rs=list(map(int,rad.split()));rx,ry=rs if len(rs)==2 else (rs[0],rs[0]);sign=1 if op=='dilate' else -1;box=(70-sign*rx,40-sign*ry,130+sign*rx,80+sign*ry);empty=box[0]>=box[2] or box[1]>=box[3]
   png=page.locator('#probe').screenshot(omit_background=True);im=Image.open(io.BytesIO(png)).convert('RGBA');raw=im.tobytes();target_alpha=round(255*float(opacity));bad=0
   for y in range(im.height):
    for x in range(im.width):
     want=not empty and box[0]<=x+.5<box[2] and box[1]<=y+.5<box[3];r0,g,b0,aa=im.getpixel((x,y))
     if abs(aa-(target_alpha if want else 0))>1 or (want and max(abs(v-c) for v,c in zip((r0,g,b0),color))>2):bad+=1
   assert bad==0,(a,box,im.getchannel('A').getbbox(),bad)
   assert im.getchannel('A').getbbox()==(None if empty else box)
   cases.append(dict(viewport=w,actual=a,expectedBBox=None if empty else box,actualBBox=im.getchannel('A').getbbox(),alpha=target_alpha,width=im.width,height=im.height,rgba_hex=raw.hex(),png_sha256=hashlib.sha256(png).hexdigest()))
   if op=='erode' and rad=='22' and opacity=='1':
    try:assert im.getchannel('A').getbbox() is not None
    except AssertionError:negative.append(dict(assumption='erosion never removes entire rectangle',actual=a))
    else:raise AssertionError('V0 passed')
  page.evaluate("document.body.style.background='';document.querySelector('main').style.visibility='';probe.removeAttribute('style')");page.locator('#op').select_option('dilate');page.locator('#radius').select_option('4 2');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native morphology complete RGBA pixels PASS')
