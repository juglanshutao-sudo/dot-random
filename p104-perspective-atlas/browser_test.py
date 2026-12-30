import os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri());assert x.evaluate('v.vps[0]===null && v.vps[1]===null && v.vps[2][0]===360')
 x.locator('#two').click();assert x.evaluate('v.visible.some(f=>f.n[0]===-1)&&v.edges.some(e=>e.visible&&e.axis===2)');assert x.evaluate('v.vps[0]!==null&&v.vps[1]===null&&Math.abs(v.vps[0][1]-c.horizon)<1e-8');x.locator('#three').click();assert x.evaluate('v.vps.every(p=>p!==null)')
 x.locator('#height').fill('4');a=x.evaluate('c.horizon');x.locator('#height').fill('-1');assert x.evaluate('c.horizon')==a;assert x.evaluate('v.visible.some(f=>f.n[1]===-1)')
 x.locator('#hidden').check();x.locator('#guides').uncheck();assert x.locator('#scene line').count()==13
 x.locator('#guides').check();x.locator('#height').fill('4');x.locator('#pitch').fill('10');x.locator('#yaw').fill('30');x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 for k,val in [('distance','7'),('focal','380'),('width','5'),('boxHeight','4'),('pitch','-15'),('yaw','-35')]:x.locator('#'+k).fill(val)
 assert x.evaluate('v.points.every(p=>p[2]>0)')
 x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS one/two/three vanishing directions, horizon independence, hidden edges, extrema, mobile offline')
