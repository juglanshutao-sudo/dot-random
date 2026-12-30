import os,pathlib,itertools,json,time
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
def stable(page):
 last=None;stable_count=0;start=time.monotonic()
 while time.monotonic()-start<15:
  z=page.evaluate('reading()');v=z['scroll'];stable_count=stable_count+1 if last==v else 0;last=v
  if stable_count>=5 and time.monotonic()-start>.4:return z
  page.wait_for_timeout(70)
 raise AssertionError('native scroll did not settle')
def verify(z,mode,req=None):
 assert z['starts']==[12+144*i for i in range(6)],z
 assert z['positions']==[max(0,min(z['max'],x-z['pad'])) for x in z['starts']]
 assert 0<=z['scroll']<=z['max'] and abs(z['near']['distance']-min(abs(z['scroll']-x) for x in z['positions']))<.01
 if mode=='mandatory':assert z['near']['distance']<=1,(z,req)
 if mode=='none' and req is not None:assert abs(z['scroll']-max(0,min(z['max'],req)))<=1
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);data=[];wheel=[]
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri())
  for mode,bw,pad in itertools.product(['none','mandatory','proximity'],[180,300,420],[0,12,24]):
   page.evaluate('([m,w,p])=>preset(m,w,p)',[mode,bw,pad])
   for req in [0,50,150,333,1200]:
    z=page.evaluate('async p=>{go(p);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return reading()}',req);verify(z,mode,req)
    if w==1440:data.append({'mode':mode,'requestedWidth':bw,'pad':pad,'request':req,'actual':z})
  for mode in ['none','mandatory','proximity']:
   page.evaluate('m=>preset(m,260,12)',mode);before=stable(page);box=page.locator('#scroller').bounding_box();page.mouse.move(box['x']+box['width']/2,box['y']+40);page.mouse.wheel(190,0);z=stable(page);assert z['scroll']>before['scroll'];verify(z,mode);wheel.append({'viewport':w,'mode':mode,'before':before['scroll'],'after':z})
  page.locator('#width').fill('0');assert page.locator('#out').is_hidden();page.locator('#width').fill('260');assert page.locator('#out').is_visible();page.locator('#requested').fill('67');assert '尚未滚动' in page.locator('#requestInfo').inner_text();page.locator('#go').click();stable(page)
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  page.locator('#mode').select_option('mandatory');page.locator('#next').click();stable(page);page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/scroll.json').write_text(json.dumps({'browser':b.version,'cases':data,'wheel':wheel},indent=2));b.close()
print('270 actual direct scroll requests, six physical wheel events with settled polling, native geometry/mandatory candidates/no-snap offsets, mobile/invalid/stale PASS')
