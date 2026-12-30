from pathlib import Path
import os,math,hashlib
from playwright.sync_api import sync_playwright
root=(Path(__file__).resolve().parents[4]/'p148-pascal-pistons')
print('SHA',hashlib.sha256((root/'index.html').read_bytes()).hexdigest())
def near(a,b,rel=1e-9,eps=1e-10):assert math.isclose(a,b,rel_tol=rel,abs_tol=eps),(a,b)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 cases=[(10,50,100,10),(50,10,100,10),(1,100,1000,50),(100,1,1000,50),(1,1,0,50),(100,100,1000,0),(10,20,0,0),(12.3,55.1,789.2,14.7)]
 for A1,A2,F1,s1 in cases:
  params=dict(A1=A1,A2=A2,F1=F1,s1=s1)
  for k,v in params.items():pg.locator('#'+k).fill(str(v))
  pg.locator('#solve').click();r=pg.evaluate('p=>M.solve(p)',params)
  # SI conservation of displaced volume and virtual work.
  a=A1*1e-4;b2=A2*1e-4;x=s1*.01;vol=a*x;y=vol/b2;pressure=F1/a;force=pressure*b2;work=pressure*vol
  near(r['pressure'],pressure);near(r['F2'],force);near(r['s2']*.01,y);near(r['volume']*1e-6,vol);near(r['volume2']*1e-6,vol);near(r['work1'],work);near(r['work2'],work)
  near(r['pressureResidual'],0,eps=max(1e-8,pressure*1e-12));near(r['workResidual'],0);near(r['volumeResidual'],0)
  pg.locator('#pos').fill('37')
  ui=[float(x) for x in pg.locator('#stats b').all_inner_texts()]
  for got,want in zip(ui,[37,s1*.37,y*100*.37,vol*1e6*.37]):near(got,want,rel=6e-6)
  print('PASS SI Pascal work-volume oracle',params)
 pg.locator('#A1').fill('0');pg.locator('#solve').click();assert '无效' in pg.locator('#status').inner_text() and pg.locator('#pos').is_disabled()
 pg.locator('#reset').click();pg.locator('#swap').click();assert pg.locator('#A1').input_value()=='50' and pg.locator('#A2').input_value()=='10'
 for width in [320,1440]:
  pg.set_viewport_size({'width':width,'height':950});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not errs,errs;assert all(u.startswith(('file:','blob:','data:')) for u in req)
 print('PASS 8 SI oracle cases, real slider, invalid, swap, 320/1440 and offline');b.close()
