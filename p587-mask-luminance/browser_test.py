import os,pathlib,json,io,base64,gzip,hashlib
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];raw=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for a in [.25,.5,1]:
   page.locator('#a').select_option(str(a))
   for pair in [0,1]:
    page.locator('#pair').select_option(str(pair));r=page.evaluate('records')
    for mode in ['alpha','luminance']:
     page.locator('#alphaLayer').evaluate('(e,m)=>e.style.maskMode=m',mode)
     im=Image.open(io.BytesIO(page.locator('#alpha').screenshot())).convert('RGB');iw,ih=im.size;rgb=im.tobytes();raw.append(base64.b64encode(rgb).decode());idx=len(raw)-1
     for i,x in enumerate(r):
      px=(int((i+.5)*iw/8),ih//2);actual=list(im.getpixel(px));expected=x['ra' if mode=='alpha' else 'rl']
      assert max(abs(v-z) for v,z in zip(actual,expected))<=3,(w,a,pair,mode,x,actual,expected)
      cases.append({'viewport':w,'mode':mode,'input':x,'actual':actual,'pixel':px,'size':[iw,ih],'rawIndex':idx,'sha':hashlib.sha256(rgb).hexdigest()})
    page.locator('#alphaLayer').evaluate("e=>e.style.maskMode='alpha'")
  page.locator('#a').select_option('1');page.locator('#pair').select_option('1');assert page.evaluate("records[1].ml===0&&records[1].ma===1")
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
blob=json.dumps(raw,separators=(',',':')).encode();(root/'evidence/raw.json.gz').write_bytes(gzip.compress(blob,mtime=0));(root/'evidence/raw.sha256').write_text(hashlib.sha256(blob).hexdigest()+'\n')
print('192 native mask-mode center pixels, same-origin screenshots and prediction tolerance 3, dual viewport PASS')
