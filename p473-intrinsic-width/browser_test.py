import os,pathlib,itertools,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);data=[]
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
  for parent,a,wrap in itertools.product([80,120,220,270,640],[[30],[60,120,90],[260,40,260],[40,40,40,40,40,40],[260]*6],[False,True]):
   r=page.evaluate('([w,a,b])=>preset(w,a.join(","),b)',[parent,a,wrap]);maxw=sum(a);minw=max(a) if wrap else maxw;fit=min(maxw,max(minw,parent))
   for z,width in zip(r,[minw,maxw,fit]):
    assert abs(z['width']-width)<.03,(parent,a,wrap,z,width)
    x=y=0;coords=[]
    for atom in a:
     if x and x+atom>width+0.01:x=0;y+=32
     coords.append((x,y));x+=atom
    assert z['lines']==y//32+1 and abs(z['height']-(y+32))<.03
    for ch,(x,y),atom in zip(z['children'],coords,a):assert abs(ch['x']-x)<.03 and abs(ch['y']-y)<.03 and ch['w']==atom and ch['h']==32,(z,ch,x,y)
   if w==1440:data.append({'parent':parent,'atoms':a,'wrap':wrap,'actual':r})
  page.locator('#atoms').fill('bad');assert page.locator('#out').is_hidden();page.locator('#middle').click();assert page.locator('#out').is_visible() and '220.00' in page.locator('#mFit').inner_text()
  page.locator('#wrap').uncheck();assert '270.00' in page.locator('#mMin').inner_text();page.locator('#middle').click()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/layout.json').write_text(json.dumps({'browser':b.version,'cases':data},indent=2));b.close()
print('100 actual input cases, 300 native probe layouts with independent width/line/atomic rect formula, stale invalid and no overflow PASS')
