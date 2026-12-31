import os,pathlib,json,io,gzip,base64,hashlib,itertools
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];raw=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for v in [1440,320]:
  page=b.new_page(viewport={'width':v,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('#scene').evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
  for w,h,m,c in itertools.product([60,100],[40,60],['meet','none'],[0,1]):
   for id,x in [('w',w),('h',h),('par',m),('color',c)]:page.locator('#'+id).select_option(value=str(x))
   r=page.evaluate('record');assert (r['w'],r['h'],r['m'],r['p'])==(w,h,m,c)
   im=Image.open(io.BytesIO(page.locator('#scene').screenshot())).convert('RGB');iw,ih=im.size;assert (iw,ih)==(220,160);bits=im.tobytes();raw.append(base64.b64encode(bits).decode());idx=len(raw)-1
   for a in r['rows']:
    assert a['actual']==a['expected'],(r,a)
    x,y,ww,hh=a['actual']
    for fraction,expected in [(.25,[36,115,170] if c==0 else [50,155,90]),(.75,[225,120,42])]:
     pt=[int(x+fraction*ww),int(y+hh/2)];actual=list(im.getpixel(tuple(pt)));assert actual==expected,(r,a,pt,actual,expected)
     cases.append({'viewport':v,'r':r,'row':a,'pixel':pt,'size':[iw,ih],'rawIndex':idx,'sha':hashlib.sha256(bits).hexdigest(),'actual':actual,'fraction':fraction})
  page.locator('#scene').evaluate("e=>e.removeAttribute('style')");page.locator('#par').select_option(value='meet');page.locator('#w').select_option(value='100');page.locator('#h').select_option(value='60');assert page.evaluate('record.rows[0].actual')==[20,20,100,50]
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if v==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
blob=json.dumps(raw,separators=(',',':')).encode();(root/'evidence/raw.json.gz').write_bytes(gzip.compress(blob,mtime=0));(root/'evidence/raw.sha256').write_text(hashlib.sha256(blob).hexdigest()+'\n')
print('128 actual use instance color pixels from 32 SVG captures, actual bbox and inheritance verified dual width PASS')
