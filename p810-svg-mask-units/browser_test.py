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
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  page.evaluate("document.body.style.background='transparent';document.querySelector('main').style.visibility='hidden';probe.style.cssText='position:fixed;left:0;top:0;margin:0;visibility:visible;background:transparent;z-index:9999'")
  for units,x,ww,opacity in itertools.product(['objectBoundingBox','userSpaceOnUse'],[40,70],[80,100],['1','0.5']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(units=units,x=x,w=ww,alpha=opacity))
   assert a['units']==units and a['contentUnits']=='userSpaceOnUse'
   box=(x+ww/4,45,x+ww*3/4,75) if units=='objectBoundingBox' else (max(x,50),30,min(x+ww,100),60)
   png=page.locator('#probe').screenshot(omit_background=True);im=Image.open(io.BytesIO(png)).convert('RGBA');alpha=im.getchannel('A').tobytes();expected=round(255*float(opacity));bad=0
   for yy in range(im.height):
    for xx in range(im.width):
     want=expected if box[0]<=xx+.5<box[2] and box[1]<=yy+.5<box[3] else 0
     if abs(alpha[yy*im.width+xx]-want)>1:bad+=1
   assert bad==0,(a,box,expected,bad,im.getchannel('A').getbbox())
   area=sum(v>0 for v in alpha);assert area==(box[2]-box[0])*(box[3]-box[1])
   cases.append(dict(viewport=w,actual=a,expectedBox=box,actualBox=im.getchannel('A').getbbox(),area=area,alphaExpected=expected,width=im.width,height=im.height,alpha_hex=alpha.hex(),png_sha256=hashlib.sha256(png).hexdigest()))
   if units=='objectBoundingBox' and x==40 and ww==80 and opacity=='1':
    try:assert im.getchannel('A').getbbox()==(50,30,100,60)
    except AssertionError:negative.append(dict(assumption='mask region always user coords',actual=a,pixelBox=im.getchannel('A').getbbox()))
    else:raise AssertionError('V0 passed')
  page.evaluate("document.body.style.background='';document.querySelector('main').style.visibility='';probe.removeAttribute('style')")
  page.locator('#units').select_option('objectBoundingBox');page.locator('#alpha').select_option('0.5');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native SVG maskUnits alpha bitmap observations PASS')
