import os,pathlib,json,gzip,hashlib,io
from PIL import Image
from playwright.sync_api import sync_playwright
from oracle import verify,summary
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 br=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);records=[]
 for width in [1440,320]:
  page=br.new_page(viewport={'width':width,'height':900},device_scale_factor=1,offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
  for wt in [0,25,50,75,100]:
   # Native CSS preview grid for an efficient screenshot of the same source expressions.
   rows=page.evaluate('''w=>{document.getElementById("measureGrid")?.remove();let el=document.createElement("div");el.id="measureGrid";el.style.cssText="display:grid;grid-template-columns:repeat(3,60px);gap:4px;width:max-content;background:white;padding:4px;";document.body.append(el);return Model.pairs.map((p,i)=>{let v=Model.config(...p,String(w)),rs=Model.spaces.map(s=>Model.mix(v,s));for(let s of Model.spaces){let d=document.createElement("div");d.style.cssText="width:60px;height:36px;background:"+Model.css(v,s);el.append(d)}return{v,rows:rs}})}''',wt)
   im=Image.open(io.BytesIO(page.locator('#measureGrid').screenshot())).convert('RGB')
   for i,r in enumerate(rows):
    r['actual']=[list(im.getpixel((4+j*64+30,4+i*40+18))) for j in range(3)];r['viewport']=width;verify(r);records.append(r)
   page.evaluate('document.getElementById("measureGrid").remove()')
  page.locator('#a').fill('invalid');assert page.locator('#out').is_hidden();page.locator('#run').click();assert page.locator('#out').is_hidden();page.locator('#pair').select_option('1');assert page.locator('#out').is_visible()
  z=page.evaluate('last');actual=[]
  for j in range(3):
   im=Image.open(io.BytesIO(page.locator('#mix'+str(j)).screenshot())).convert('RGB');actual.append(list(im.getpixel((im.width//2,im.height//2))))
  verify({'v':z['v'],'rows':z['rows'],'actual':actual})
  page.locator('#pair').select_option('2');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 raw=json.dumps({'browser':br.version,'cases':records},separators=(',',':')).encode();(root/'evidence/pixels.json.gz').write_bytes(gzip.compress(raw,mtime=0));(root/'evidence/pixels.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n');br.close()
summary(records)
print('120 actual native color-mix input conditions / 360 center pixels, in-gamut independent XYZ comparison, visible UI pixel check and stale/no overflow PASS')
