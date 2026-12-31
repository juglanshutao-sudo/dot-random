import os,pathlib,json,io,gzip,base64,hashlib,itertools,math
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];raw=[];palettes=[[[20,40,200],[220,170,30]],[[235,20,110],[30,170,140]]]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for v in [1440,320]:
  page=b.new_page(viewport={'width':v,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('#scene').evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
  for width,left,pal,mode in itertools.product([80,120],[20,80],[0,1],['objectBoundingBox','userSpaceOnUse']):
   page.locator('#width').select_option(str(width));page.locator('#left').select_option(str(left));page.locator('#palette').select_option(str(pal));page.locator('#mode').select_option(mode);r=page.evaluate('record');assert r['unit']==(2 if mode=='objectBoundingBox' else 1);assert r['boxes'][1]['x']==left and r['boxes'][1]['w']==width
   im=Image.open(io.BytesIO(page.locator('#scene').screenshot())).convert('RGB');iw,ih=im.size;bits=im.tobytes();raw.append(base64.b64encode(bits).decode());idx=len(raw)-1
   assert (iw,ih)==(220,150)
   for box in r['boxes']:
    for f in [.2,.5,.8]:
     px=(int(box['x']+f*box['w']),int(box['y']+box['h']/2));x=px[0]+.5;t=(x-box['x'])/box['w'] if mode=='objectBoundingBox' else (x-20)/180;t=max(0,min(1,t));expected=[math.floor(a+(b-a)*t+.5) for a,b in zip(*palettes[pal])];actual=list(im.getpixel(px));assert max(abs(a-b) for a,b in zip(actual,expected))<=3,(r,px,expected,actual)
     cases.append({'viewport':v,'r':r,'box':box,'pixel':px,'size':[iw,ih],'rawIndex':idx,'sha':hashlib.sha256(bits).hexdigest(),'actual':actual})
  page.locator('#scene').evaluate("e=>e.removeAttribute('style')");page.locator('#mode').select_option('userSpaceOnUse');page.locator('#width').select_option('120');page.locator('#left').select_option('80');assert page.evaluate('record.boxes[1].w')==120
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if v==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
blob=json.dumps(raw,separators=(',',':')).encode();(root/'evidence/raw.json.gz').write_bytes(gzip.compress(blob,mtime=0));(root/'evidence/raw.sha256').write_text(hashlib.sha256(blob).hexdigest()+'\n')
print('192 native SVG gradient center pixels and bounds, same-origin captures, dual width PASS')
