from pathlib import Path
import os,math,hashlib
from playwright.sync_api import sync_playwright
root=(Path(__file__).resolve().parents[4]/'p132-dielectric-stack')
print('SHA',hashlib.sha256((root/'index.html').read_bytes()).hexdigest())
def near(a,b,rel=1e-9,eps=1e-18):assert math.isclose(a,b,rel_tol=rel,abs_tol=eps),(a,b)
eps0=8.8541878128e-12
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 cases=[('V',100,1,2,2,4,12,1),('V',100,1,2,2,2,-12,1),('V',1,.1,20,1,100,100,1),('V',1000,20,.1,100,1,0,1),('Q',100,1,2,2,4,12,-25),('Q',1,20,.1,1,100,12,100),('Q',1000,.1,.1,100,100,12,0),('Q',250,4,5,3,10,12,3)]
 for mode,area,d1,d2,k1,k2,V,Q in cases:
  args=dict(mode=mode,area=area,d1=d1,d2=d2,k1=k1,k2=k2,V=V,Q=Q)
  pg.locator('#mode').select_option(mode)
  for k in ['area','d1','d2','k1','k2','V','Q']:
   if pg.locator('#'+k).is_enabled():pg.locator('#'+k).fill(str(args[k]))
  pg.locator('#solve').click()
  r=pg.evaluate('p=>M.solve(p)',args)
  A=area/10000;C1=eps0*k1*A/(d1/1000);C2=eps0*k2*A/(d2/1000)
  C=C1*C2/(C1+C2)
  q0=C*V if mode=='V' else Q*1e-9
  v1=q0/C1;v2=q0/C2;totalV=v1+v2;energy1=q0*q0/(2*C1);energy2=q0*q0/(2*C2)
  near(r['C'],C);near(r['Q'],q0);near(r['V'],totalV);near(r['U'],energy1+energy2)
  for row,ci,d,k,vi,u in zip(r['rows'],[C1,C2],[d1,d2],[k1,k2],[v1,v2],[energy1,energy2]):
   near(row['C'],ci);near(row['V'],vi);near(row['D'],q0/A);near(row['E'],vi/(d/1000));near(row['U'],u);near(row['u'],u/(A*d/1000))
  for i,x in enumerate([C*1e12,totalV,q0*1e9,(energy1+energy2)*1e9]):
   near(float(pg.locator('#stats b').nth(i).inner_text()),x,rel=6e-6,eps=1e-8)
  print('PASS series-capacitor independent oracle',args)
 pg.locator('#area').fill('0');pg.locator('#solve').click();assert '无效' in pg.locator('#status').inner_text()
 pg.locator('#area').fill('');assert pg.locator('#stats b').count()==0
 pg.locator('#area').fill('100');pg.locator('#solve').click()
 for width in [320,1440]:
  pg.set_viewport_size({'width':width,'height':950});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not errs,errs;assert all(u.startswith(('file:','blob:','data:')) for u in req)
 print('PASS 8 cases, series/energy/field units, UI boundary, 320/1440 and offline');b.close()
