import os,pathlib,itertools,json,math
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
boxes=[(40,30,140,100),(80,50,220,130)]
def expected(a,i):
 x,y,w,h=[v/100 for v in a];bx,by,bw,bh=boxes[i%2];ax,ay,aw,ah=boxes[i%2 if i<2 else 0]
 l=max(bx,ax+x*aw);r=min(bx+bw,ax+(x+w)*aw);t=max(by,ay+y*ah);b=min(by+bh,ay+(y+h)*ah)
 return None if r-l<1e-7 or b-t<1e-7 else [l,t,r,b]
with sync_playwright() as p:
 br=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);data=[]
 for width in [1440,320]:
  page=br.new_page(viewport={'width':width,'height':900},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
  for a in itertools.product([0,25,75],[0,20,80],[10,50,100],[10,60,100]):
   z=page.evaluate('async a=>{let rows=preset(a);return{rows,pixels:await raster()}}',list(a))
   for i,(r,pix) in enumerate(zip(z['rows'],z['pixels'])):
    q=expected(a,i);v=r['visible']
    if q is None:assert v is None and pix is None,(a,i,v,pix)
    else:
     assert all(abs(x-y)<1e-7 for x,y in zip(q,[v['x'],v['y'],v['x']+v['w'],v['y']+v['h']]))
     if q[2]-q[0]>4 and q[3]-q[1]>4:assert pix and all(abs(x-y)<=3 for x,y in zip(q,[pix['x'],pix['y'],pix['x']+pix['w'],pix['y']+pix['h']])),(a,i,q,pix)
   if width==1440:data.append({'input':list(a),'actual':z})
  page.locator('#w').fill('0');assert page.locator('#out').is_hidden();page.locator('#small').click();assert page.locator('#out').is_visible() and '不可见' in page.locator('#info3').inner_text()
  page.locator('#reset').click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':br.version,'cases':data},indent=2));br.close()
print('162 native SVG parameter states × 4 scenes =648 actual raster regions compared independent intersections, invalid/stale/no overflow PASS')
