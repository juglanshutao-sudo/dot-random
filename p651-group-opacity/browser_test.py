import os,pathlib,json,io,gzip,base64,hashlib,itertools
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];raw=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('#group').evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
  for a,pal in itertools.product([.25,.5,.75,1],[0,1,2]):
   page.locator('#alpha').select_option(value=str(a) if a!=1 else '1');page.locator('#palette').select_option(value=str(pal));r=page.evaluate('records')
   for mode in ['group','child']:
    page.evaluate('([m,a,p])=>apply("group",m,a,p)',[mode,a,pal]);im=Image.open(io.BytesIO(page.locator('#group').screenshot())).convert('RGB');iw,ih=im.size;assert (iw,ih)==(224,80);bits=im.tobytes();raw.append(base64.b64encode(bits).decode());idx=len(raw)-1
    for x,pt in zip(r,[(4,4),(40,40),(110,40),(185,40)]):
     actual=list(im.getpixel(pt));assert max(abs(v-z) for v,z in zip(actual,x[mode]))<=3,(w,a,pal,mode,x,actual)
     cases.append({'viewport':w,'mode':mode,'input':x,'actual':actual,'pixel':pt,'size':[iw,ih],'rawIndex':idx,'sha':hashlib.sha256(bits).hexdigest()})
   page.evaluate('([a,p])=>apply("group","group",a,p)',[a,pal])
  page.locator('#group').evaluate("e=>{e.style.position='';e.style.left='';e.style.top='';e.style.zIndex='';e.style.outline=''}");page.locator('#alpha').select_option(value='0.5');page.locator('#palette').select_option(value='0');assert page.evaluate('records[2].group.join()!==records[2].child.join()')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
blob=json.dumps(raw,separators=(',',':')).encode();(root/'evidence/raw.json.gz').write_bytes(gzip.compress(blob,mtime=0));(root/'evidence/raw.sha256').write_text(hashlib.sha256(blob).hexdigest()+'\n')
print('192 actual group-vs-child opacity RGB samples from 48 captures, dual viewport PASS')
