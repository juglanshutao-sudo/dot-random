from pathlib import Path
import json,math,os,hashlib
import numpy as np
from scipy.integrate import quad
from playwright.sync_api import sync_playwright
p=next(Path(__file__).resolve().parents[4].glob('p353-*'))
ds=json.loads((p/'evidence/experiment.json').read_text());assert len(ds)==180
mx=[0,0,0];wins=[0,0,0];seen={}
for z in ds:
 L,x,r,I,N=[z[k] for k in ['L','x','r','I','N']]
 a,b=-L/2-x,L/2-x
 key=(L,x,r,I)
 if key not in seen:
  fun=lambda s:r/(s*s+r*r)**1.5
  seen[key]=1e-7*I*quad(fun,a,b,points=[0] if a<0<b else None,epsabs=1e-12,epsrel=1e-12,limit=300)[0]
 exact=seen[key];h=np.longdouble(L)/N
 # high-precision vector grid and weighted reductions
 a=np.longdouble(a);rho=np.longdouble(r);factor=np.longdouble('1e-7')*I*h
 mid=a+(np.arange(N,dtype=np.longdouble)+.5)*h;nodes=a+np.arange(N+1,dtype=np.longdouble)*h
 vals=lambda s:rho/(s*s+rho*rho)**np.longdouble(1.5)
 m=float(factor*sum(vals(mid)));v=vals(nodes);v[0]*=.5;v[-1]*=.5;t=float(factor*sum(v))
 for i,(ref,k) in enumerate([(exact,'exact'),(m,'mid'),(t,'trap')]):
  e=abs(z[k]-ref)/abs(ref);mx[i]=max(mx[i],e);assert e<1e-10,(z,k,e)
 for k in ['mid','trap']:
  err=abs(z[k]-z['exact']);assert abs(z[k+'Error']-err)<1e-20 and abs(z[k+'Rel']-err/abs(z['exact']))<1e-12
 d=z['midError']-z['trapError'];wins[0 if d<0 else 1 if d>0 else 2]+=1
print('180 pairs 36 geometries: adaptive SciPy integral, vector long-double Riemann rules, exact/midpoint/trapezoid relative max',mx,'mid/trap/tie',wins)
if (p/'index.html').exists():
 with sync_playwright() as w:
  b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
  for width in [320,1440]:
   q=b.new_page(viewport={'width':width,'height':850},offline=True);err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri());print(width,q.locator('input').evaluate_all('(es)=>es.map(e=>[e.id,e.value])'),q.locator('button').all_text_contents());q.locator('#I').fill('-2');q.locator('#x').fill('-20');q.locator('#L').fill('.1');q.locator('#r').fill('.01');q.locator('#N').fill('10000');assert q.locator('#table tr').count()==0;q.locator('#solve').click();assert float(q.locator('#stats b').first.inner_text())<0;q.locator('#I').fill('0');q.locator('#solve').click();assert float(q.locator('#stats b').first.inner_text())==0;q.locator('#r').fill('');q.locator('#solve').click();assert q.locator('#table tr').count()==0;assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not req;q.close()
  b.close()
 print('SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
