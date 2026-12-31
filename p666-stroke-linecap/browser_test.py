import os,pathlib,json,io,gzip,base64,hashlib,itertools,math
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];raw=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for v in [1440,320]:
  page=b.new_page(viewport={'width':v,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('#butt').evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
  for L,w in itertools.product([0,40,100],[8,16,24]):
   page.locator('#len').select_option(value=str(L));page.locator('#w').select_option(value=str(w));r=page.evaluate('records');assert all(x['length']==L for x in r)
   for cap in ['butt','round','square']:
    page.evaluate('([c,L,w])=>apply("butt",c,L,w)',[cap,L,w]);im=Image.open(io.BytesIO(page.locator('#butt').screenshot())).convert('RGB');iw,ih=im.size;assert (iw,ih)==(220,60);bits=im.tobytes();raw.append(base64.b64encode(bits).decode());idx=len(raw)-1
    pix=list(im.getdata());assert all(max(x)-min(x)<=1 for x in pix);pts=[(i%iw,i//iw) for i,x in enumerate(pix) if x[0]<128];bbox=[min(x for x,y in pts),min(y for x,y in pts),max(x for x,y in pts)+1,max(y for x,y in pts)+1] if pts else None;area=sum(255-x[0] for x in pix)/255
    R=w//2;ext=0 if cap=='butt' else R;expected=None if L==0 and cap=='butt' else [60-ext,30-R,60+L+ext,30+R];A=L*w+(0 if cap=='butt' else w*w if cap=='square' else math.pi*R*R)
    assert bbox==expected,(L,w,cap,bbox,expected)
    assert abs(area-A)<(1e-8 if cap!='round' else max(4,A*.02)),(L,w,cap,area,A)
    cases.append({'viewport':v,'L':L,'w':w,'cap':cap,'actual':{'bbox':bbox,'area':area,'thresholdPixels':len(pts)},'rawIndex':idx,'size':[iw,ih],'sha':hashlib.sha256(bits).hexdigest()})
   page.evaluate('([L,w])=>apply("butt","butt",L,w)',[L,w])
  page.locator('#butt').evaluate("e=>e.removeAttribute('style')");page.locator('#len').select_option(value='0');page.locator('#w').select_option(value='24');assert page.evaluate('records[0].reference.bbox===null&&records[1].reference.area>0')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if v==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
blob=json.dumps(raw,separators=(',',':')).encode();(root/'evidence/raw.json.gz').write_bytes(gzip.compress(blob,mtime=0));(root/'evidence/raw.sha256').write_text(hashlib.sha256(blob).hexdigest()+'\n')
print('54 native SVG cap raster captures, exact bbox and area bound, dual widths PASS')
