from pathlib import Path
import os,sys,json,hashlib,math
import numpy as np
from scipy.integrate import solve_ivp
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p529-vanderpol-convergence'
rows=json.loads((p/'evidence/experiment.json').read_text()); assert len(rows)==24
# independent LSODA method, no author event approximator
fine=[]
for mu in sorted({r['mu'] for r in rows}):
 def f(t,Y): return [Y[1],mu*(1-Y[0]**2)*Y[1]-Y[0]]
 def cross(t,Y):return Y[0]
 cross.direction=1
 ref=solve_ivp(f,(0,100),(2,0),method='LSODA',rtol=2e-12,atol=2e-14,t_eval=[12,100],events=cross)
 assert ref.success
 t=ref.t_events[0]; T=t[-1]-t[-2]
 if mu==0:assert abs(T-2*math.pi)<1e-8 and np.linalg.norm(ref.y[:,0]-[2*math.cos(12),-2*math.sin(12)])<1e-8
 a=sorted([r for r in rows if r['mu']==mu],key=lambda r:-r['h'])
 errs=[]
 for r in a:
  assert len(r['events'])==len(t) and np.max(abs(np.array(r['events'])-t))<.1
  errs.append(np.linalg.norm(np.array(r['probe'])-ref.y[:,0]))
 assert all(x>y for x,y in zip(errs,errs[1:])),errs
 fine.append((mu,errs[-1],abs(a[-1]['period']-T)))
assert max(x[1] for x in fine)<1e-5 and max(x[2] for x in fine)<1e-4
print('LSODA reference',fine)
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
  pg.goto((p/'index.html').as_uri());pg.locator('#mu').fill('0');assert '等待' in pg.locator('#status').inner_text();assert pg.locator('#rows tr').count()==0;pg.locator('#solve').click();assert pg.locator('#rows tr').count()==3
  assert abs(float(pg.locator('#rows tr').last.locator('td').last.inner_text())-2*math.pi)<1e-4;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not errors;pg.close()
 b.close()
print('PASS native dual width mu=0 period, stale, exact SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
