from pathlib import Path
import os,sys,json,hashlib,subprocess,math
import numpy as np
from scipy.integrate import quad
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p452-hertz-contact'
rng=np.random.default_rng(452)
rows=[[float(rng.uniform(1,100)),float(rng.uniform(.01,1000)),float(rng.uniform(1,400)),float(rng.uniform(0,.49)),float(rng.uniform(1,400)),float(rng.uniform(0,.49))] for _ in range(96)]+[[1,0,1,.49,400,0],[1,1000,1,.49,1,.49],[100,1e-9,400,.49,400,.49]]
js="const M=require('./model.js');const x=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(x.map(r=>M.solve(...r))))"
zs=json.loads(subprocess.run(['node','-e',js],cwd=p,input=json.dumps(rows),text=True,capture_output=True,check=True).stdout);maxforce=0
for q,z in zip(rows,zs):
 rmm,F,E1,nu1,E2,nu2=q;R=rmm*1e-3
 E=1/((1-nu1**2)/(E1*1e9)+(1-nu2**2)/(E2*1e9))
 assert math.isclose(z['E'],E,rel_tol=1e-13)
 if F==0:
  assert z['contact']==False and all(z[k]==0 for k in ('a','delta','p0','forceIntegral','back','k'));continue
 a=z['a'];delta=z['delta'];p0=z['p0'];assert math.isclose(a*a,R*delta,rel_tol=1e-13)
 # Independent nonlinear equation in indentation, derivative with central finite differences, and actual radial pressure integral.
 Fcalc=4/3*E*math.sqrt(R)*delta**1.5;assert math.isclose(Fcalc,F,rel_tol=2e-13)
 h=delta*1e-5
 derivative=(4/3*E*math.sqrt(R)*(delta+h)**1.5-4/3*E*math.sqrt(R)*(delta-h)**1.5)/(2*h)
 assert math.isclose(derivative,z['k'],rel_tol=2e-9)
 force=quad(lambda u:2*math.pi*a*a*p0*u*math.sqrt(max(0,1-u*u)),0,1,epsabs=max(F*1e-10,1e-22),epsrel=1e-10)[0]
 assert math.isclose(force,F,rel_tol=1e-10) and math.isclose(z['forceIntegral'],F,rel_tol=1e-6)
 assert math.isclose(z['mean'],F/(math.pi*a*a),rel_tol=1e-13) and z['small']==(a/R<=.05)
 maxforce=max(maxforce,abs(z['forceIntegral']/F-1))
print('P452',len(rows),'independent indentation load, numeric tangent stiffness and radial quadrature, max Simpson load rel error',maxforce,flush=True)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  ctx=b.new_context(viewport={'width':width,'height':900},offline=True);pg=ctx.new_page();err=[];net=[]
  pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((p/'index.html').resolve().as_uri())
  for k,v in [('r','40'),('F','99'),('E1','20'),('v1','0.2'),('E2','150'),('v2','0.4')]:pg.fill('#'+k,v)
  assert pg.locator('#metrics b').count()==0;pg.click('#solve')
  E=1/((1-.2**2)/(20e9)+(1-.4**2)/(150e9));a=(3*99*.04/(4*E))**(1/3)
  assert math.isclose(float(pg.locator('#metrics b').nth(1).inner_text()),a*1000,rel_tol=5e-5)
  pg.click('#free');assert '零载荷' in pg.locator('#valid').inner_text()
  pg.fill('#v1','.5');pg.click('#solve');assert pg.locator('#metrics b').count()==0
  assert not err and not net and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  print(width,'live parameters, actual radius, zero load, invalid rejection, no overflow/network PASS',flush=True);ctx.close()
 b.close()
print('entry SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
