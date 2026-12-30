import os,sys,json,hashlib,subprocess,math
import numpy as np
from scipy.integrate import solve_ivp
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
def path(n):return next(root.glob('p'+str(n)+'-*'))
def sha(n):return hashlib.sha256((path(n)/'index.html').read_bytes()).hexdigest()
def evaluate(n,rows):
 js="const m=require('./model.js');let x=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(x.map(r=>m.solve(...r))))"
 return json.loads(subprocess.run(['node','-e',js],cwd=path(n),input=json.dumps(rows),text=True,capture_output=True,check=True).stdout)
rng=np.random.default_rng(671)
rows=[[mode,*rng.integers(-9500,9500,3).tolist(),float(rng.uniform(1,400)),float(rng.uniform(0,.49))] for mode in ('rect','delta') for _ in range(48)]+[['rect',100,100,100,200,.3],['delta',100,100,100,200,.3]]
for (mode,a,b,c,E,nu),z in zip(rows,evaluate(434,rows)):
 angles=np.deg2rad([0,45,90] if mode=='rect' else [0,60,120]);M=np.stack([np.cos(angles)**2,np.sin(angles)**2,np.sin(angles)*np.cos(angles)],1)
 x,y,g=np.linalg.solve(M,[a,b,c]);T=np.array([[x,g/2],[g/2,y]]);val,vec=np.linalg.eigh(T)
 assert np.allclose([z['x'],z['y'],z['g']],[x,y,g],atol=1e-10)
 assert np.allclose([z['e2'],z['e1']],val,atol=1e-10)
 if abs(val[1]-val[0])>1e-9:
  theta=np.deg2rad(z['t']);u=np.array([np.cos(theta),np.sin(theta)]);assert np.allclose(T@u,val[1]*u,atol=1e-8)
 else:assert z['t'] is None
 mu=E/(2*(1+nu))*1e-3;sig=2*mu*T+2*mu*nu/(1-nu)*np.trace(T)*np.eye(2)
 assert np.allclose([z['sx'],z['sy'],z['tau']],[sig[0,0],sig[1,1],sig[0,1]],atol=1e-8)
 assert np.allclose([z['s2'],z['s1']],np.linalg.eigvalsh(sig),atol=1e-8)
print('P434',len(rows),'matrix inversion, eigensystem, independent plane stress law PASS',sha(434),flush=True)
rows=[[v for r in range(3) for v in [float(rng.uniform(0,10000)),float(rng.uniform(-360,360))]] for _ in range(97)]+[[100,0,100,-120,100,120],[100,0,100,120,100,-120],[0,0,0,0,0,0]]
# Vandermonde synthesis matrix and independent linear solve.
w=complex(-.5,math.sqrt(3)/2);A=np.array([[1,1,1],[1,w**2,w],[1,w,w**2]])
for r,z in zip(rows,evaluate(435,rows)):
 v=np.array([r[i]*np.exp(1j*r[i+1]*math.pi/180) for i in (0,2,4)])
 expected=np.linalg.solve(A,v);actual=np.array([complex(*z[k]) for k in ('zero','positive','negative')]);assert np.allclose(expected,actual,atol=1e-10)
 assert np.allclose(A@actual,v,atol=1e-10)
 assert z['res']<1e-8
print('P435',len(rows),'independent complex matrix synthesis/inversion, reconstruction PASS',sha(435),flush=True)
rows=[]
for _ in range(72):
 rf=float(rng.uniform(500,2000));rows.append([10**float(rng.uniform(-2,1)),float(rng.uniform(rf+1,10000)),rf,10**float(rng.uniform(math.log10(.0005),1)),float(rng.uniform(0,10000))])
for [rmm,rs,rf,mu,t],z in zip(rows,evaluate(436,rows)):
 r=rmm*.001;volume=4*math.pi*r**3/3;area=math.pi*r*r;mass=volume*rs;F=volume*(rs-rf)*9.81
 # Solve dimensionless ODE, terminal scale from force balance; not author's closed-form solution.
 for i,(drag,coeff) in enumerate(((1,6*math.pi*mu*r),(2,.5*rf*.44*area))):
  v=(F/coeff)**(1/drag);tau=mass*v/F;u=z['rows'][i];assert math.isclose(u['v'],v,rel_tol=1e-12) and math.isclose(u['tau'],tau,rel_tol=1e-12)
  re=2*r*rf*v/mu;assert math.isclose(u['re'],re,rel_tol=1e-12)
  assert u['valid']==(re<=.1 if i==0 else 1000<=re<=200000)
  T=min(t/tau,40);sol=solve_ivp(lambda t,y:1-y**drag,[0,T],[0.],rtol=1e-10,atol=1e-12)
  assert abs(sol.y[0,-1]-u['vAt']/v)<2e-8
  sol=solve_ivp(lambda t,y:1-y**drag,[0,u['t95']/tau],[0.],rtol=1e-10,atol=1e-12)
  assert abs(sol.y[0,-1]-.95)<2e-8
print('P436',len(rows),'force balance, independent dimensionless ODE and 95% settling times PASS',sha(436),flush=True)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for n in (434,435,436):
  for width in (1440,320):
   ctx=b.new_context(viewport={'width':width,'height':900},offline=True);pg=ctx.new_page();err=[];remote=[]
   pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((path(n)/'index.html').resolve().as_uri())
   if n==434:
    pg.select_option('#mode','delta');pg.fill('#a','13');pg.fill('#b','-71');pg.fill('#c','245');assert pg.locator('#rows tr').count()==0;pg.click('#solve');assert pg.locator('#rows tr').count()==3
    assert 'εx=13.000' in pg.locator('#components').inner_text()
    pg.fill('#nu','0.499');pg.click('#solve');assert pg.locator('#rows tr').count()==0
   elif n==435:
    pg.click('#single');assert all('33.333' in s for s in pg.locator('#metrics b').all_inner_texts()[:3]);pg.fill('#am','10001');assert pg.locator('#rows tr').count()==0;pg.click('#solve');assert pg.locator('#rows tr').count()==0
    pg.click('#pos');assert pg.locator('#rows tr').count()==3
   else:
    pg.fill('#r','0.05');pg.fill('#rs','2000');pg.fill('#rf','1000');pg.fill('#mu','0.1');pg.fill('#t','0');assert pg.locator('#rows tr').count()==0;pg.click('#solve');assert pg.locator('#rows tr').count()==2
    assert pg.locator('#rows').inner_text().count('0.0000e+0')==2;pg.fill('#rs','1000');pg.click('#solve');assert pg.locator('#rows tr').count()==0
   assert not err and not remote and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   print('P'+str(n),width,'actual browser additional inputs, stale, invalid rejection, no overflow/network PASS',flush=True);ctx.close()
 b.close()
