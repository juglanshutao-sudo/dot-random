import sys,os,math,re
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);phi=(1+math.sqrt(5))/2;P={(math.floor(i*phi),math.floor(i*phi*phi)) for i in range(21)};P|={(b,a)for a,b in P}
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  colors=pg.locator('#table rect').evaluate_all('(xs)=>xs.slice(0,441).map(e=>e.getAttribute("fill"))');assert len(colors)==441
  for i,z in enumerate(colors):assert (z=='#76af96')==((i//21,i%21) in P)
  for a,b in [(20,20),(0,20),(1,2),(2,1)]:
   pg.locator('#startA').fill(str(a));pg.locator('#startB').fill(str(b));pg.locator('#reset').click()
   prior=pg.locator('#heaps').inner_text()
   pg.locator('#count').fill('0');pg.locator('#move').click();assert pg.locator('#heaps').inner_text()==prior
   while a+b:
    pg.locator('#hint').click();s=pg.locator('#status').inner_text();m=re.search(r'建议取A (\d+)、B (\d+)',s);assert m
    x,y=map(int,m.groups());assert x<=a and y<=b and x+y>0 and (x==0 or y==0 or x==y)
    if (a,b) not in P:assert (a-x,b-y) in P
    mode='A' if y==0 else 'B' if x==0 else 'both'
    if mode=='both':
     opts=pg.locator('#mode option').evaluate_all('(xs)=>xs.map(e=>e.value)');mode=next(z for z in opts if z not in ['A','B'])
    pg.locator('#mode').select_option(mode);pg.locator('#count').fill(str(max(x,y)));pg.locator('#move').click()
    a-=x;b-=y;assert pg.locator('#heaps').inner_text()==f'A {a} · B {b}'
    assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert '终局' in pg.locator('#status').inner_text()
   pg.locator('#undo').click();assert not pg.locator('#move').is_disabled()
  assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  assert not errors and not net;print('Chrome',w,'441 strategy colors, 4 actual games, legal/invalid, optimal hint, undo, bbox/offline PASS')
  ctx.close()
 browser.close()
