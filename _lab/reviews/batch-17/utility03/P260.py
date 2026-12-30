from pathlib import Path
from decimal import Decimal as D,getcontext
import os,math,json,subprocess,hashlib
from playwright.sync_api import sync_playwright
getcontext().prec=80
p=(Path(__file__).resolve().parents[4]/'p260-specific-energy')
sha='8da8d97870cb034ac90ba8824d7f6772750046248dac6e6a85ea4767839afd2c'
assert hashlib.sha256((p/'index.html').read_bytes()).hexdigest()==sha
g=D('9.81')
def oracle(case):
 b,Q,E=map(lambda x:D(str(x)),case);q=Q/b
 # Critical derivative 1-q²/(g*y³)=0; Newton cube root in physical units.
 target=q*q/g;yc=D(float(target)**(1/3))
 for _ in range(20):yc=(2*yc+target/(yc*yc))/3
 ec=yc*D('1.5');tol=D(8)*D(2)**-52*max(E,ec)
 if abs(E-ec)<=tol:mode='critical';ys=[yc]
 elif E<ec:mode='none';ys=[]
 else:
  mode='two';ys=[]
  # polynomial y³-Ey²+q²/(2g) = 0; unique root each monotone energy branch.
  f=lambda y:y*y*(y-E)+target/2
  for lo,hi,left in [(D(0),yc,True),(yc,E,False)]:
   for _ in range(300):
    m=(lo+hi)/2
    if f(m)>0 if left else f(m)<0:lo=m
    else:hi=m
   ys.append((lo+hi)/2)
 return {'yc':float(yc),'Ec':float(ec),'mode':mode,'roots':[dict(y=float(y),V=float(q/y),Fr=float(q/y/(g*y).sqrt()),E=float(y+q*q/(2*g*y*y))) for y in ys]}
cases=[]
for b,Q in [(100,.001),(.01,1000),(2,3),(1,.001),(.01,.001),(100,1000)]:
 yc=(Q/b)**(2/3)/(9.81**(1/3));ec=1.5*yc
 for ratio in [.5,1,1+1e-10,1.001,2,10]:
  E=ec*ratio
  if .001<=E<=1e4:cases.append([b,Q,E])
 for E in [.001,1e4]:cases.append([b,Q,E])
js="const M=require("+json.dumps(str(p/'model.js'))+");let cases=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(cases.map(c=>M.solve(...c))));"
res=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for c,r in zip(cases,res):
 o=oracle(c);assert r['mode']==o['mode'] and len(r['roots'])==len(o['roots']),(c,r['mode'],o['mode'])
 for k in ['yc','Ec']:assert math.isclose(r[k],o[k],rel_tol=1e-12)
 for x,y in zip(r['roots'],o['roots']):
  for k in ['y','V','Fr','E']:assert math.isclose(x[k],y[k],rel_tol=1e-8,abs_tol=1e-12),(c,k,x[k],y[k])
print('PASS',len(cases),'independent Decimal critical derivative and cubic bisection')
with sync_playwright() as play:
 b=play.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  q=b.new_page(viewport={'width':width,'height':900},offline=True);errs=[];req=[]
  q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
  for c in [[2,3,2],[100,.001,10000],[.01,1000,.001],[.01,1000,10000]]:
   o=oracle(c)
   for k,v in zip(['b','Q','E'],c):q.locator('#'+k).fill(str(v))
   q.locator('#solve').click()
   vals=q.locator('#stats b').all()
   assert math.isclose(float(vals[0].inner_text()),o['yc'],rel_tol=2e-7)
   assert math.isclose(float(vals[1].inner_text()),o['Ec'],rel_tol=2e-7)
   assert q.locator('#result tr').count()==len(o['roots'])
   for tr,v in zip(q.locator('#result tr').all(),o['roots']):
    for j,k in enumerate(['y','V','Fr','E'],1):assert math.isclose(float(tr.locator('td').nth(j).inner_text()),v[k],rel_tol=2e-7,abs_tol=1e-12)
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert q.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.x+b.width<=v.width&&b.y>=0&&b.y+b.height<=v.height})')
  q.locator('#b').fill('100');q.locator('#Q').fill('.001');q.locator('#E').fill('1');q.locator('#solve').click()
  for key,label in [('none','无根'),('critical','临界')]:
   q.locator('#'+key).click();assert q.locator('#E').input_value()=='1' and q.locator('#result tr').count()==2 and ('无法演示'+label) in q.locator('#status').inner_text()
  q.locator('#reset').click();q.locator('#critical').click();assert q.locator('#result tr').count()==1
  q.locator('#none').click();assert q.locator('#result tr').count()==0 and '无正' in q.locator('#status').inner_text()
  q.locator('#Q').fill('0');assert not q.locator('#stats b').count();q.locator('#solve').click();assert not q.locator('#stats b').count()
  q.locator('#reset').click()
  assert not errs and all(x.startswith(('file:','blob:','data:')) for x in req)
  q.screenshot(path=str(Path(__file__).parent/f'P260-{width}.png'),full_page=True);q.close();print(width,'PASS actual UI numerical roots, critical/no, extreme SVG, invalid/stale, offline')
 b.close()
