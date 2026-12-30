from pathlib import Path
from decimal import Decimal as D,getcontext
import os,math,json,subprocess,hashlib
from playwright.sync_api import sync_playwright
getcontext().prec=70
p=(Path(__file__).resolve().parents[4]/'p244-circular-couette')
sha='693bc67cca6beab26df008d6ed0a537238fa8b9ce4c4dcbb3943ff6bfa237c80'
assert hashlib.sha256((p/'index.html').read_bytes()).hexdigest()==sha
assert json.loads((p/'project.json').read_text())['version']=='0.1.0'
pi=D('3.141592653589793238462643383279502884197169399375105820974944')
def oracle(c):
 ri,ro,L,mu,wi,wo=map(lambda x:D(str(x)),c);ri/=1000;ro/=1000;wi*=pi/30;wo*=pi/30
 # constant torque from 2π L r² τ; τ=μ r dΩ/dr => Ω gradient proportional r^-3
 integ=(1/ri**2-1/ro**2)/2
 torque=2*pi*L*mu*(wo-wi)/integ
 power=torque*(wo-wi)
 def sample(t):
  r=ri+(ro-ri)*D(str(t));omega=wi+(wo-wi)*(1/ri**2-1/r**2)/(2*integ)
  return dict(v=float(omega*r),omega=float(omega),tau=float(torque/(2*pi*L*r*r)))
 return dict(ti=float(torque),to=float(-torque),diss=float(power),samples=[sample(i) for i in [0,.1,.5,.9,1]])
cases=[(ri,ro,L,mu,wi,wo) for ri,ro in [(1,1.1),(20,40),(499.9,500),(1,500)] for L,mu in [(.01,.0001),(10,100),(.1,1)] for wi,wo in [(0,0),(100,100),(100,0),(0,100),(-10000,10000),(10000,-10000),(100,-100)]]
js="const M=require("+json.dumps(str(p/'model.js'))+");let cases=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(cases.map(c=>{let a=M.solve(...c);return {...a,samples:[0,.1,.5,.9,1].map(t=>a.sample(t===1?a.ro:t===0?a.ri:a.ri+(a.ro-a.ri)*t))}})));"
res=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for c,r in zip(cases,res):
 o=oracle(c)
 for k in ['ti','to','diss']:assert math.isclose(r[k],o[k],rel_tol=1e-10,abs_tol=1e-10),(c,k,r[k],o[k])
 for a,z in zip(r['samples'],o['samples']):
  for k,v in z.items():assert math.isclose(a[k],v,rel_tol=1e-9,abs_tol=1e-9),(c,k,a[k],v)
 assert r['diss']>=0
print('PASS',len(cases),'independent Decimal torque balance/integral, 5 radial samples each')
with sync_playwright() as play:
 b=play.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  q=b.new_page(viewport={'width':width,'height':900},offline=True);errs=[];req=[]
  q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
  for c in [(20,40,.1,1,100,0),(20,40,.1,1,100,100),(499.9,500,10,100,10000,-10000),(1,500,.01,.0001,-100,100)]:
   o=oracle(c)
   for k,v in zip(['Ri','Ro','L','mu','rpmi','rpmo'],c):q.locator('#'+k).fill(str(v))
   q.locator('#solve').click()
   for z,k in zip(q.locator('#stats b').all(),['ti','to','diss']):assert math.isclose(float(z.inner_text()),o[k],rel_tol=2e-6,abs_tol=1e-8)
   for tr,s in zip(q.locator('#result tr').all(),[o['samples'][0],o['samples'][2],o['samples'][4]]):
    for j,k in enumerate(['v','omega','tau'],1):assert math.isclose(float(tr.locator('td').nth(j).inner_text()),s[k],rel_tol=2e-6,abs_tol=1e-8)
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   for id in ['diagram','velocity','shear']:assert q.locator('#'+id+' text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.x+b.width<=v.width&&b.y>=0&&b.y+b.height<=v.height})')
  q.locator('#Ro').fill('0');assert not q.locator('#result tr').count();q.locator('#solve').click();assert not q.locator('#stats b').count()
  q.locator('#reset').click()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs and all(x.startswith(('file:','blob:','data:')) for x in req)
  q.screenshot(path=str(Path(__file__).parent/f'P244-{width}.png'),full_page=True);q.close();print(width,'PASS 4 independent UI, thin gap/extremes, co/counter, SVG fit, invalid/stale, offline')
 b.close()
