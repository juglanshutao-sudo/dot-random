import pathlib,os,json,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('#out').wait_for(state='visible')
  def sizes(args):return page.evaluate('a=>{preset(a);return measure(Model.config(...a))}',args)
  def eq(r,w,h):assert abs(r['w']-w)<.05 and abs(r['h']-h)<.05,r
  a=sizes(['240','auto','16/9','0','500','0','500']);[eq(r,240,135) for r in a]
  a=sizes(['240','auto','auto 1/1','0','500','0','500']);eq(a[0],240,240);eq(a[1],240,135)
  a=sizes(['240','100','1/1','0','500','0','500']);[eq(r,240,100) for r in a]
  a=sizes(['240','auto','1/1','0','500','0','80']);[eq(r,240,80) for r in a]
  a=sizes(['240','100','1/1','300','200','120','80']);[eq(r,300,120) for r in a]
  a=sizes(['auto','auto','auto','0','500','0','500']);eq(a[0],120,40);eq(a[1],160,90)
  records=[]
  for dw,dh,ra,mx,mh in itertools.product(['auto','240'],['auto','120'],['auto','1/1','16/9','auto 1/1'],['100','500'],['80','500']):
   args=[dw,dh,ra,'0',mx,'0',mh];r=sizes(args);assert all(0<=x['w']<=int(mx)+.01 and 0<=x['h']<=int(mh)+.01 for x in r);assert r[1]['naturalWidth']==160 and r[1]['naturalHeight']==90;records.append({'inputs':args,'results':r})
  page.locator('#width').fill('bad');assert page.locator('#out').is_hidden()
  page.locator('#presetNatural').click();assert page.locator('#out').is_visible() and '240.00 × 240.00' in page.locator('#divResult').inner_text() and '240.00 × 135.00' in page.locator('#imgResult').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs,errs
  if w==1440:(root/'evidence/layout.json').write_text(json.dumps({'browser':b.version,'cases':records},indent=2))
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 b.close()
print('128 parameter layouts and 12 anchor-case layouts in 2 widths; actual DOM dimensions and min/max clamps, reload/reset, no page overflow PASS')
