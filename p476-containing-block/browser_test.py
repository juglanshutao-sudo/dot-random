import os,pathlib,itertools,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);rows=[]
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri())
  for po,pi,to,ti,u,xy in itertools.product([False,True],[False,True],['none','identity','move'],['none','identity','move'],['px','pct'],[(0,0),(13,37),(80,80)]):
   a=[po,pi,to,ti,u,*xy];z=page.evaluate('a=>preset(a)',a);cb='inner' if pi or ti!='none' else 'outer' if po or to!='none' else 'stage';assert z['cb']==z['offsetParent']==cb,(a,z)
   r=z['rects'][cb];tx,ty=xy;x=r['x']+r['border']+(tx if u=='px' else (r['w']-2*r['border'])*tx/100);y=r['y']+r['border']+(ty if u=='px' else (r['h']-2*r['border'])*ty/100)
   assert abs(z['rects']['target']['x']-x)<.03 and abs(z['rects']['target']['y']-y)<.03 and abs(z['expected']['x']-x)<.03 and abs(z['expected']['y']-y)<.03,(a,z,x,y)
   assert z['rects']['target']['w']==32 and z['rects']['target']['h']==24
   if w==1440:rows.append({'input':a,'actual':z})
  page.locator('#left').fill('-1');assert page.locator('#out').is_hidden();page.locator('#stagePreset').click();assert 'stage · 浏览器 offsetParent stage' in page.locator('#cbInfo').inner_text()
  page.locator('#outerPreset').click();assert 'outer · 浏览器 offsetParent outer' in page.locator('#cbInfo').inner_text()
  page.locator('#innerPreset').click();assert 'inner · 浏览器 offsetParent inner' in page.locator('#cbInfo').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':rows},indent=2));b.close()
print('432 actual absolute-position states, offsetParent/nearest CB, measured target vs independent padding-box formula, px/percent and translated ancestors, stale/no overflow PASS')
