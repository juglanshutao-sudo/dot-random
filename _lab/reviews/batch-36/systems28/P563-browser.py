import os,sys,math,hashlib,cmath,re
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]);assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
def unpack(s):
 a,sign,b=re.fullmatch(r'(.+) ([+−]) j(.+)',s).groups();return complex(float(a),float(b)*(1 if sign=='+' else -1))
def close(a,b):
 return math.isclose(a,b,rel_tol=5.2e-5,abs_tol=1.05e-11)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for vals in [(2,1,2,1,2,1),(.5,-5,.5,5,10,0),(10,5,.5,-5,10,5),(.5,0,10,0,.5,5),(1.1,2.2,8.8,-3.3,6.6,4.4)]:
   for key,v in zip(['RA','XA','RB','XB','RC','XC'],vals):pg.locator('#'+key).fill(str(v))
   assert pg.locator('#metrics b').count()==0 and not pg.locator('#chart').inner_html() and not pg.locator('#rows').inner_html()
   pg.locator('#solve').click();V=[cmath.exp(-2j*math.pi*i/3) for i in range(3)];Z=[complex(*vals[2*i:2*i+2]) for i in range(3)];N=sum(v/z for v,z in zip(V,Z))/sum(1/z for z in Z);U=[v-N for v in V];I=[v/z for v,z in zip(U,Z)];Ic=[v/z for v,z in zip(V,Z)];expect=[abs(N),abs(sum(Ic)),0,max(map(abs,U))]
   for x,y in zip(pg.locator('#metrics b').all_inner_texts(),expect):assert close(float(x),y),(x,y)
   for i,row in enumerate(pg.locator('#rows tr').all()):
    cells=row.locator('td').all_inner_texts()
    for x,y in zip(cells[1:],(V[i],U[i],Ic[i],I[i])):
     q=unpack(x);assert close(q.real,y.real) and close(q.imag,y.imag),(q,y)
   assert pg.locator('#chart circle').count()==5
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#RA').fill('0');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#balanced').click();assert close(float(pg.locator('#metrics b').first.inner_text()),0)
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p563-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: five independent complex cases, all phase rows, floating/connected/stale/invalid/reset, SVG/overflow/offline')
 b.close()
