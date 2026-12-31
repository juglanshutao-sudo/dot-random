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
color=(23,111,162,255);maps={'red':(1,0),'lime':(0,1),'yellow':(1,1)}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate("document.body.style.background='transparent';document.querySelector('main').style.visibility='hidden';probe.style.cssText='position:fixed;left:0;top:0;margin:0;visibility:visible;background:transparent;z-index:9999'")
  for m,ch,scale in itertools.product(maps,['RG','GR'],[0,8,16]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(map=m,channel=ch,scale=scale));cx,cy=maps[m] if ch=='RG' else maps[m][::-1];dx=int(-scale*(cx-.5));dy=int(-scale*(cy-.5));box=(70+dx,40+dy,130+dx,80+dy)
   png=page.locator('#probe').screenshot(omit_background=True);im=Image.open(io.BytesIO(png)).convert('RGBA');bad=0
   for y in range(im.height):
    for x in range(im.width):
     want=color if box[0]<=x<box[2] and box[1]<=y<box[3] else (0,0,0,0);px=im.getpixel((x,y));bad+=int(max(abs(u-v) for u,v in zip(px,want))>1)
   assert bad==0 and im.getchannel('A').getbbox()==box,(a,bad,box,im.getchannel('A').getbbox())
   cases.append(dict(viewport=w,actual=a,expectedShift=[dx,dy],expectedBBox=box,actualBBox=im.getchannel('A').getbbox(),width=im.width,height=im.height,rgba_hex=im.tobytes().hex(),png_sha256=hashlib.sha256(png).hexdigest()))
   if m=='red' and ch=='RG' and scale==8:
    try:assert box[0]==74
    except AssertionError:negative.append(dict(assumption='positive sample displacement moves graphic right',actual=a,actualBBox=im.getchannel('A').getbbox()))
    else:raise AssertionError('V0 passed')
  page.evaluate("document.body.style.background='';document.querySelector('main').style.visibility='';probe.removeAttribute('style')");page.locator('#map').select_option('red');page.locator('#channel').select_option('RG');page.locator('#scale').select_option('16');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native displacement map full RGBA coordinate states PASS')
