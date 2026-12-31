import os,pathlib,json,io,gzip,base64,hashlib,itertools
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];raw=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('#auto').evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
  for a,m,pair in itertools.product([.25,.5,1],['normal','multiply','screen'],[0,1]):
   page.locator('#a').select_option(str(a));page.locator('#mode').select_option(m);page.locator('#pair').select_option(str(pair));r=page.evaluate('records')
   for iso in [False,True]:
    page.evaluate('([iso,a,m,p])=>apply("auto",iso,a,m,p)',[iso,a,m,pair]);im=Image.open(io.BytesIO(page.locator('#auto').screenshot())).convert('RGB');iw,ih=im.size;assert (iw,ih)==(224,80);bits=im.tobytes();raw.append(base64.b64encode(bits).decode());idx=len(raw)-1
    for i,x in enumerate(r):
     px=(int((i//2+.5)*iw/4),60 if x['inside'] else 20);actual=list(im.getpixel(px));expect=x['isolate' if iso else 'auto'];assert max(abs(v-z) for v,z in zip(actual,expect))<=3,(w,a,m,pair,iso,x,actual,expect)
     cases.append({'viewport':w,'iso':iso,'input':x,'actual':actual,'pixel':px,'size':[iw,ih],'rawIndex':idx,'sha':hashlib.sha256(bits).hexdigest()})
   page.evaluate('([a,m,p])=>apply("auto",false,a,m,p)',[a,m,pair])
  page.locator('#auto').evaluate("e=>{e.style.position='';e.style.left='';e.style.top='';e.style.zIndex='';e.style.outline=''}");page.locator('#a').select_option('1');page.locator('#mode').select_option('multiply');page.locator('#pair').select_option('0');assert page.evaluate("records[0].auto.join()!==records[0].isolate.join()")
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
blob=json.dumps(raw,separators=(',',':')).encode();(root/'evidence/raw.json.gz').write_bytes(gzip.compress(blob,mtime=0));(root/'evidence/raw.sha256').write_text(hashlib.sha256(blob).hexdigest()+'\n')
print('576 native mix-blend pixels from 72 same-origin captures, isolation compositing reference dual width PASS')
