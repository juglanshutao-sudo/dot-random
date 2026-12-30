import os,sys,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]);assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for vals,kind,omega,center in [((2,0,0,1,0,3),'有限瞬心',1,(-1,0)),((2,1,1,0,1,0),'纯平移（无有限瞬心）',0,None),((1,1,0,0,0,0),'瞬时静止',0,None),((1,0,0,0,1,0),'不相容',None,None),((-.01,0,0,1,0,.995),'有限瞬心',.5,(-2,0)),((0,3,1,1,-2,1),'有限瞬心',1,(-1,1))]:
   for key,v in zip(['x','y','ax','ay','bx','by'],vals):pg.locator('#'+key).fill(str(v))
   assert pg.locator('#metrics b').count()==0 and not pg.locator('#chart').inner_html()
   pg.locator('#solve').click();txt=pg.locator('#metrics b').all_inner_texts();assert txt[0]==kind,(txt,kind)
   if omega is None:assert txt[1]=='不可定义'
   else:assert math.isclose(float(txt[1]),omega,rel_tol=5.2e-5,abs_tol=1e-9)
   x,y,ax,ay,bx,by=vals;assert math.isclose(float(txt[2]),x*(bx-ax)+y*(by-ay),rel_tol=5.2e-5,abs_tol=1e-9)
   if center is None:assert txt[3]=='无唯一有限点'
   else:
    for x,y in zip(map(float,txt[3].split(', ')),center):assert math.isclose(x,y,rel_tol=5.2e-5,abs_tol=1e-9)
   assert pg.locator('#chart circle').count()==(3 if center else 2)
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#x').fill('0');pg.locator('#y').fill('0');pg.locator('#solve').click();assert '重合' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#parallel').click();assert pg.locator('#metrics b').first.inner_text()=='有限瞬心'
  pg.locator('#translate').click();assert '纯平移' in pg.locator('#metrics b').first.inner_text()
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p578-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: six independent motion cases all metrics, singular/incompatible/stale/invalid/reset, SVG/overflow/offline')
 b.close()
