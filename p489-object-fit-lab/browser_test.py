import os,pathlib,itertools,json,io,math
from PIL import Image
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
colors=[(229,90,68),(236,183,75),(86,165,122),(72,121,184)]
def expected(a):
 w,h,mode,x,y=a
 if mode=='fill':cw,ch=w,h
 else:
  s={'contain':min(w/160,h/100),'cover':max(w/160,h/100),'none':1,'scale-down':min(1,w/160,h/100)}[mode];cw,ch=160*s,100*s
 X=(w-cw)*x/100;Y=(h-ch)*y/100;v=[]
 for i in range(4):
  l=max(0,X+i%2*cw/2);r=min(w,X+(i%2+1)*cw/2);t=max(0,Y+i//2*ch/2);b=min(h,Y+(i//2+1)*ch/2);v.append(None if r<=l or b<=t else [l,t,r,b])
 return v
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);records=[]
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('#out').wait_for(state='visible')
  for (bw,bh),mode,(x,y) in itertools.product([(80,60),(120,180),(240,80),(240,220)],['contain','cover','fill','none','scale-down'],[(0,0),(50,50),(100,100),(0,100)]):
   a=[bw,bh,mode,x,y];r=page.evaluate('a=>preset(a)',a);e=expected(a);assert r['rect']=={'w':bw,'h':bh} and r['fit']==mode
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot(timeout=90000))).convert('RGB');assert abs(im.width-bw)<=1 and abs(im.height-bh)<=1,(w,a,im.size,page.locator('#probe').bounding_box())
   raw=list(im.getdata());px=[]
   for i,c in enumerate(colors):
    coords=[(j%im.width,j//im.width) for j,v in enumerate(raw) if v==c]
    z=None if not coords else [min(v[0] for v in coords),min(v[1] for v in coords),max(v[0] for v in coords)+1,max(v[1] for v in coords)+1]
    px.append(z)
    q=e[i];ref=r['geometry']['visible'][i]
    if q is None:assert z is None and ref is None,(a,i,q,z,ref)
    else:
     assert all(abs(a1-b1)<1e-8 for a1,b1 in zip([ref['x'],ref['y'],ref['x']+ref['w'],ref['y']+ref['h']],q))
     if q[2]-q[0]>=3 and q[3]-q[1]>=3:assert z is not None and all(abs(u-v)<=2 for u,v in zip(z,q)),(a,i,z,q)
   if w==1440:records.append({'input':a,'actual':r,'pixels':px})
  page.locator('#width').fill('79');assert page.locator('#out').is_hidden();page.locator('#width').fill('200');page.locator('#mode').select_option('cover');page.locator('#height').fill('180');page.locator('#center').click()
  assert page.locator('#out').is_visible() and page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':b.version,'cases':records},indent=2));b.close()
print('160 actual IMG screenshots / 640 color-region extents against independent CSS fit and clipping math, native element rects, stale/no overflow PASS')
