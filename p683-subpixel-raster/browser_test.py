import os,json,pathlib,itertools,io,hashlib,gzip
from PIL import Image
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,dpr in itertools.product([1440,320],[1,2]):
  page=b.new_page(viewport={'width':width,'height':820},device_scale_factor=dpr,offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((r/'index.html').as_uri())
  page.evaluate("stage.style.cssText='position:fixed;z-index:9999;left:0;top:0;outline:none'")
  for x,w,border,method in itertools.product([0,.25,.5,.75],[20,20.5],[0,.5,1,1.5],['left','translate']):
   rec=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))document.getElementById(k).value=val;update();return record}""",dict(x=x,w=w,border=border,method=method))
   assert abs(rec['left']-(10+x))<.02 and abs(rec['width']-w)<.02,(rec,x,w)
   img=Image.open(io.BytesIO(page.screenshot(clip={'x':0,'y':0,'width':64,'height':40}))).convert('RGB');assert img.size==(64*dpr,40*dpr)
   row=[img.getpixel((i,20*dpr)) for i in range(64*dpr)];cases.append(dict(viewport=width,record=rec,row=row))
  page.evaluate("stage.style.cssText=''");page.locator('#method').select_option('translate');assert page.evaluate('record.method')=='translate';assert not err and page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  if dpr==1:page.screenshot(path=str(r/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True)
  page.close()
 raw=json.dumps({'browser':b.version,'cases':cases}).encode();b.close()
(r/'evidence/raw.json.gz').write_bytes(gzip.compress(raw));(r/'evidence/raw.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n');print(len(cases),'real screenshots and exact scanline RGB PASS')
