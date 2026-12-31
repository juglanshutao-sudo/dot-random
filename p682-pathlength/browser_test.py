import json,gzip,hashlib,pathlib,os,itertools,io
from PIL import Image
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':820},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((r/'index.html').as_uri())
  page.evaluate("svg.style.cssText='position:fixed;left:0;top:0;z-index:9999;background:white'")
  for length,cal,dash in itertools.product([60,120,180],[30,60,120,180],[5,10,15]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))document.getElementById(k).value=val;update();return record}""",dict(length=length,cal=cal,dash=dash));assert a['native']==length
   im=Image.open(io.BytesIO(page.screenshot(clip={'x':0,'y':0,'width':200,'height':60}))).convert('RGB');row=[im.getpixel((x,20))[0] for x in range(200)];cases.append(dict(viewport=width,actual=a,row=row))
   d=a['pred'];errors=0
   for x,red in enumerate(row):
    u=x+.5-10
    if abs(u)<.8 or abs(u-length)<.8 or abs(u/d-round(u/d))*d<.8:continue
    expect=0<=u<length and int(u//d)%2==0
    errors+=(red<128)!=expect
   assert errors==0,(a,errors)
  page.evaluate("svg.style.cssText='display:block;background:white'");page.locator('#cal').select_option('60');assert page.evaluate('record.cal')==60;assert not err and page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(r/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 raw=json.dumps({'browser':b.version,'cases':cases}).encode();b.close()
(r/'evidence/raw.json.gz').write_bytes(gzip.compress(raw));(r/'evidence/raw.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n');print(len(cases),'actual SVG raster scanlines PASS')
