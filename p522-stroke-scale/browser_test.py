import os,pathlib,itertools,json,io
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
def coverage(im,axis):
 # White background and opaque red channel35. Integrate anti-aliased central cross-section.
 W,H=im.size
 pixels=[im.getpixel((W//2,y))[0] for y in range(H)] if axis=='v' else [im.getpixel((x,H//2))[0] for x in range(W)]
 return sum((255-x)/(255-35) for x in pixels),pixels
with sync_playwright() as p:
 br=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);records=[]
 for width in [1440,320]:
  page=br.new_page(viewport={'width':width,'height':900},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
  for sx,sy,sw,d in itertools.product([50,100,200],[50,100,200],[4,10],['h','v']):
   z=page.evaluate('a=>preset(a)',[sx,sy,sw,d]);samples=[]
   for r in z['res']:
    im=Image.open(io.BytesIO(page.locator('#'+r['id']).screenshot())).convert('RGB');th,profile=coverage(im,'v' if d=='h' else 'h');axis=[min(im.getpixel((x,y))[0] for y in range(im.height//2-2,im.height//2+3)) for x in range(im.width)] if d=='h' else [min(im.getpixel((x,y))[0] for x in range(im.width//2-2,im.width//2+3)) for y in range(im.height)];occupied=[i for i,v in enumerate(axis) if 5<=i<len(axis)-5 and v<250];le=max(occupied)-min(occupied)+1
    expected=sw if r['id']=='constant' else sw*(sy if d=='h' else sx)/100*r['k'];length=100*(sx if d=='h' else sy)/100*r['k']
    assert abs(th-expected)<=1.5 and abs(le-length)<=2.5,(width,sx,sy,sw,d,r,th,expected,le,length)
    samples.append({'id':r['id'],'k':r['k'],'thickness':th,'length':le,'profile':profile,'axis':axis})
   if width==1440:records.append({'viewport':width,'input':[sx,sy,sw,d],'actual':samples})
  page.locator('#sw').fill('0');assert page.locator('#out').is_hidden();page.locator('#anisotropic').click();assert page.locator('#out').is_visible()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/profiles.json').write_text(json.dumps({'browser':br.version,'cases':records},separators=(',',':')));br.close()
print('72 geometry states /144 actual SVG screenshots with center cross-section coverage and length vs independent perpendicular scaling, invalid/no overflow PASS')
