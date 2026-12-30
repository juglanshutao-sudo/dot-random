import os,pathlib,itertools,json,math
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
def expected(a):
 ang,sw,units,o,ref,size=a;r=math.radians(ang);s=size/10*(sw if units=='strokeWidth' else 1)
 ans=[]
 for i in range(2):
  d=-1 if i==0 else 1;x=240+d*90*math.cos(r);y=180+d*90*math.sin(r)
  t=math.radians(ang+(180 if i==0 and o=='auto-start-reverse' else 0) if o.startswith('auto') else int(o))
  pts=[(x+(u-ref)*s*math.cos(t)-(v-5)*s*math.sin(t),y+(u-ref)*s*math.sin(t)+(v-5)*s*math.cos(t)) for u,v in [(0,0),(10,5),(0,10)]]
  ans.append(pts)
 return ans
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);rows=[]
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri())
  for a in itertools.product([-90,0,30,135],[1,5],['strokeWidth','userSpaceOnUse'],['auto','auto-start-reverse','90'],[0,5,10],[10]):
   z=page.evaluate('async a=>{let g=preset(a);return {g,pixels:await pixelBounds()}}',list(a));pts=expected(a)
   for actual,e,px in zip([z['g']['first'],z['g']['last']],pts,z['pixels']):
    for q,t in zip(actual,e):assert math.dist(q,t)<1e-8
    loX=min(p[0] for p in e);hiX=max(p[0] for p in e);loY=min(p[1] for p in e);hiY=max(p[1] for p in e)
    assert px['count']>0 and abs(px['minX']-loX)<=3.1 and abs(px['maxX']+1-hiX)<=3.1 and abs(px['minY']-loY)<=3.1 and abs(px['maxY']+1-hiY)<=3.1,(a,e,px)
   if w==1440:rows.append({'input':list(a),'actual':z})
  page.locator('#angle').fill('181');assert page.locator('#out').is_hidden();page.locator('#fixed').click();assert page.locator('#out').is_visible();z=page.evaluate('pixelBounds()');assert all(x['count']>0 for x in z);page.locator('#reset').click()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs,errs
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/pixels.json').write_text(json.dumps({'browser':b.version,'cases':rows},indent=2));b.close()
print('288 native SVG render/raster cases, 576 colored marker bounds verified against independent transformed vertices and native pixel extents, stale invalid and no overflow PASS')
