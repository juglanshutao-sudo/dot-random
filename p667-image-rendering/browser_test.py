import os,pathlib,json,io,gzip,base64,hashlib,itertools,collections
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];raw=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},device_scale_factor=1,offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('#auto').evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999'}")
  for pat,s in itertools.product(range(3),[4,8,12,10,14,17,64,67]):
   page.locator('#pattern').select_option(value=str(pat));page.locator('#size').select_option(value=str(s));page.wait_for_function("document.getElementById('auto').complete&&document.getElementById('auto').naturalWidth===4")
   data=page.evaluate('({palette:M.palette,pattern:M.patterns[record.p],record})');assert data['record']=={'p':pat,'s':s};palette=[tuple(data['palette'][i]) for i in set(data['pattern'])]
   for mode in ['auto','pixelated']:
    page.locator('#auto').evaluate('(e,m)=>e.style.imageRendering=m',mode);im=Image.open(io.BytesIO(page.locator('#auto').screenshot())).convert('RGB');assert im.size==(s,s);bits=im.tobytes();raw.append(base64.b64encode(bits).decode());idx=len(raw)-1;counts=collections.Counter(im.getdata());mixed=sum(n for p,n in counts.items() if p not in palette)
    if s==4 or (mode=='pixelated' and s%4==0):
     k=s//4;assert all(im.getpixel((x,y))==tuple(data['palette'][data['pattern'][(y//k)*4+x//k]]) for y in range(s) for x in range(s)),(w,pat,s,mode,mixed)
    cases.append({'viewport':w,'p':pat,'s':s,'mode':mode,'rawIndex':idx,'sha':hashlib.sha256(bits).hexdigest(),'mixed':mixed,'unique':len(counts),'paletteCount':s*s-mixed})
   page.locator('#auto').evaluate("e=>e.style.imageRendering='auto'")
  page.locator('#auto').evaluate("e=>{e.style.position='';e.style.left='';e.style.top='';e.style.zIndex=''}");page.locator('#pattern').select_option(value='0');page.locator('#size').select_option(value='67');assert page.evaluate('record.s')==67
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
blob=json.dumps(raw,separators=(',',':')).encode();(root/'evidence/raw.json.gz').write_bytes(gzip.compress(blob,mtime=0));(root/'evidence/raw.sha256').write_text(hashlib.sha256(blob).hexdigest()+'\n')
print('96 real native image-rendering captures, integer pixelated exact nearest, native palette counts dual widths PASS')
