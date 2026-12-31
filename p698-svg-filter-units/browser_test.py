import os,pathlib,json,itertools,io,gzip,hashlib
from PIL import Image
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':820},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate("svg.style.cssText='position:fixed;left:0;top:0;z-index:9999;background:white'")
  for w,fu,pu,region in itertools.product([40,60,80],['bbox','user'],['bbox','user'],['tight','wide']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))document.getElementById(k).value=val;update();return record}""",dict(w=w,fu=fu,pu=pu,region=region))
   img=Image.open(io.BytesIO(page.screenshot(clip={'x':0,'y':0,'width':200,'height':100}))).convert('RGB');pix=list(img.getdata());black=[(i%200,i//200) for i,v in enumerate(pix) if v[0]<128];bbox=[min(x for x,y in black),min(y for x,y in black),max(x for x,y in black)+1,max(y for x,y in black)+1];assert bbox==a['expected'],(a,bbox)
   cases.append(dict(viewport=width,actual=a,bbox=bbox,mask=''.join('1' if v[0]<128 else '0' for v in pix)))
  page.evaluate("svg.style.cssText='display:block;background:white'");page.locator('#fu').select_option('bbox');page.locator('#pu').select_option('bbox');page.locator('#region').select_option('tight');assert page.evaluate("record.fu==='bbox'");assert not err and page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(r/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 raw=json.dumps(dict(browser=b.version,cases=cases)).encode();b.close()
(r/'evidence/raw.json.gz').write_bytes(gzip.compress(raw));(r/'evidence/raw.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n');print(len(cases),'native SVG filter captures PASS')
