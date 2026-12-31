import os,pathlib,json,io,base64,gzip,hashlib,itertools
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];raw=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('#box').evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
  for s,dx,blur in itertools.product(['solid','bars','ring'],[92,104],[0,3]):
   page.locator('#shape').select_option(s);page.locator('#dx').select_option(str(dx));page.locator('#blur').select_option(str(blur))
   for mode in ['box','drop']:
    page.evaluate('([m,s,d,b])=>apply("box",m,s,d,b)',[mode,s,dx,blur]);im=Image.open(io.BytesIO(page.locator('#box').screenshot())).convert('RGB');iw,ih=im.size;bits=im.tobytes();raw.append(base64.b64encode(bits).decode());idx=len(raw)-1
    pts=[];dark=0
    for y in range(ih):
     for x in range(90,iw):
      rgb=im.getpixel((x,y));assert max(rgb)-min(rgb)<=1,(x,y,rgb)
      v=255-rgb[0];dark+=v
      if v>=5:pts.append((x,y))
    box=[min(x for x,y in pts),min(y for x,y in pts),max(x for x,y in pts)+1,max(y for x,y in pts)+1]
    expect=4800 if mode=='box' or s=='solid' else 1408 if s=='bars' else 2304
    if blur==0:assert len(pts)==expect and dark==expect*255,(w,s,dx,mode,len(pts),box,expect)
    else:assert len(pts)>expect and .88*expect*255<dark<1.1*expect*255,(w,s,dx,mode,len(pts),dark,expect)
    cases.append({'viewport':w,'s':s,'dx':dx,'blur':blur,'mode':mode,'size':[iw,ih],'rawIndex':idx,'sha':hashlib.sha256(bits).hexdigest(),'count':len(pts),'bbox':box,'dark':dark,'expectedArea':expect})
   page.evaluate('([s,d,b])=>apply("box","box",s,d,b)',[s,dx,blur])
  page.locator('#box').evaluate("e=>e.removeAttribute('style')");page.locator('#shape').select_option('ring');page.locator('#dx').select_option('104');page.locator('#blur').select_option('3');assert page.evaluate('state.dropArea')==2304
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
blob=json.dumps(raw,separators=(',',':')).encode();(root/'evidence/raw.json.gz').write_bytes(gzip.compress(blob,mtime=0));(root/'evidence/raw.sha256').write_text(hashlib.sha256(blob).hexdigest()+'\n')
print('48 native same-origin shadow raster captures, exact no-blur geometry and bounded blurred metrics, dual width PASS')
