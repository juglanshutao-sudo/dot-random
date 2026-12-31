import os,pathlib,json,io,gzip,base64,hashlib,itertools
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];raw=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for v in [1440,320]:
  page=b.new_page(viewport={'width':v,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('#scene').evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
  for w,h,u,c in itertools.product([80,120],[40,60],['objectBoundingBox','userSpaceOnUse'],['objectBoundingBox','userSpaceOnUse']):
   for id,val in [('w',w),('h',h),('u',u),('c',c)]:page.locator('#'+id).select_option(str(val))
   r=page.evaluate('record');assert r['unit']==(2 if u=='objectBoundingBox' else 1) and r['contentUnit']==(2 if c=='objectBoundingBox' else 1)
   im=Image.open(io.BytesIO(page.locator('#scene').screenshot())).convert('RGB');iw,ih=im.size;assert (iw,ih)==(220,155);bits=im.tobytes();raw.append(base64.b64encode(bits).decode());idx=len(raw)-1
   for box in r['boxes']:
    x0,y0,bw,bh=map(box.get,['x','y','w','h']);ox,oy=(x0,y0) if u=='objectBoundingBox' else (0,0);px,py=(bw/4,bh/2) if u=='objectBoundingBox' else (20,20);mw,mh=(bw*.075,bh*.25) if c=='objectBoundingBox' else (6,10)
    count=0;mis=0
    for y in range(y0+1,y0+bh-1):
     for x in range(x0+1,x0+bw-1):
      actual=im.getpixel((x,y))[0]<100;expected=(x+.5-ox)%px<mw and (y+.5-oy)%py<mh;count+=1;mis+=actual!=expected
    assert mis==0,(v,r,box,count,mis)
    cases.append({'viewport':v,'r':r,'box':box,'size':[iw,ih],'rawIndex':idx,'sha':hashlib.sha256(bits).hexdigest(),'count':count,'mismatch':mis})
  page.locator('#scene').evaluate("e=>e.removeAttribute('style')");page.locator('#u').select_option('objectBoundingBox');page.locator('#c').select_option('objectBoundingBox');page.locator('#w').select_option('120');page.locator('#h').select_option('60');assert page.evaluate('record.boxes[1].reference.pitch')==[30,30]
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if v==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
blob=json.dumps(raw,separators=(',',':')).encode();(root/'evidence/raw.json.gz').write_bytes(gzip.compress(blob,mtime=0));(root/'evidence/raw.sha256').write_text(hashlib.sha256(blob).hexdigest()+'\n')
print('64 actual rectangle-pattern conditions from 32 SVG screenshots, exact interior pixel positions, dual width PASS')
