import os,pathlib,json,io,hashlib,gzip,base64
from PIL import Image,ImageChops
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];raw=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for txt,d in [('ASSEMBLY-ALPHA-12 / SENSOR-07','ltr'),('اختبار قياس الحساسات والأجهزة','rtl'),('ABC','ltr'),('نعم','rtl')]:
   for w in [80,120,200]:
    page.locator('#txt').fill(txt);page.locator('#dir').select_option(d);page.locator('#w').select_option(str(w));r=page.evaluate('records')
    assert r[0]['client']==r[1]['client']==w and r[0]['scroll']==r[1]['scroll'] and abs(r[0]['range']-r[1]['range'])<.01
    lane=page.locator('#clip');imgs=[Image.open(io.BytesIO(lane.screenshot())).convert('RGB')];lane.evaluate("e=>e.style.textOverflow='ellipsis'");imgs.append(Image.open(io.BytesIO(lane.screenshot())).convert('RGB'));lane.evaluate("e=>e.style.textOverflow=''")
    diff=ImageChops.difference(*imgs);box=diff.getbbox();n=sum(any(t) for t in diff.getdata());o=r[0]['scroll']>r[0]['client']
    assert bool(n)==o,(txt,d,w,r,box,n)
    raw.append([base64.b64encode(img.tobytes()).decode() for img in imgs]);cases.append({'viewport':width,'text':txt,'dir':d,'requestedWidth':w,'native':r,'pixelDiffCount':n,'diffBox':box,'pixelSize':imgs[0].size,'hashes':[hashlib.sha256(img.tobytes()).hexdigest() for img in imgs]})
  page.locator('#txt').fill('');assert page.evaluate('records.length===0') and page.locator('#rows tr').count()==0
  page.locator('#arabic').click();page.locator('#w').select_option('120');page.screenshot(path=str(root/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True)
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},ensure_ascii=False,indent=2));b.close()
 blob=json.dumps(raw,separators=(',',':')).encode();(root/'evidence/raster.json.gz').write_bytes(gzip.compress(blob,mtime=0));(root/'evidence/raster.sha256').write_text(hashlib.sha256(blob).hexdigest()+'\n')
print('24 native text-overflow geometry and raster comparisons, stale invalidation, dual viewport PASS')
