from pathlib import Path
import hashlib,math,random,mpmath as mp
from decimal import Decimal as D
from playwright.sync_api import sync_playwright
mp.mp.dps=70
dst=Path(__file__).parent;src=dst/'P259-v0.1.1-input.html'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='ec204c9ba1f5f5d2d1fd279b0db746ab0c5bc67c51578023dbb2b2ad60e7e029'
def oracle(v):
 L1,L2,M,i1,i2=map(lambda z:mp.mpf(str(z)),v);a=mp.matrix([[L1,M],[M,L2]])
 # independent energy quadratic form and diagonalization PSD, series current vector (1,±1)
 e=lambda x: (x.T*a*x)[0];plus=e(mp.matrix([1,1]));minus=e(mp.matrix([1,-1]));cur=e(mp.matrix([i1,i2]));mm=mp.sqrt(L1*L2)
 return [plus,minus,M/mm],[mm,M,cur/2000,plus*i1*i1/2000,minus*i1*i1/2000],D(str(v[2]))**2==D(str(v[0]))*D(str(v[1]))
def close(a,z):return math.isclose(float(a),float(z),rel_tol=5.1e-7,abs_tol=1e-10)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);defects=[]
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(259);cases=[[10,20,5,1,-1],[.001,1e6,0,1000,-1000],[1e6,1e6,1e6,1000,-1000],[.001,.081,.009,9,-1],[.01,.09,.03,3,-1],[100,100,99.999999999,1000,-1000],[1,1,0,0,0],[.1,.4,.2,2,-1]]+[[a,b,round(math.sqrt(a*b)*rng.uniform(0,.99),8),round(rng.uniform(-1000,1000),5),round(rng.uniform(-1000,1000),5)] for a,b in [[round(10**rng.uniform(-2.9,5.9),7),round(10**rng.uniform(-2.9,5.9),7)] for i in range(10)]]
  for v in cases:
   for id,x in zip(['L1','L2','M','i1','i2'],v):p.locator('#'+id).fill(str(x))
   p.locator('#solve').click();s,r,psd=oracle(v)
   for a,z in zip(p.locator('#stats b').all_inner_texts(),s):
    if not close(a,z):defects.append((width,v,'stat',a,str(z)))
   for j,z in enumerate(r):
    a=p.locator('#result tr').nth(j).locator('td').last.inner_text()
    if not close(a,z):defects.append((width,v,'table',j,a,str(z)))
   actual='满耦合' in p.locator('#status').inner_text()
   if actual!=psd:defects.append((width,v,'PSD classification',actual,psd))
   assert p.locator('#diagram text').evaluate_all('(a)=>a.every(e=>{let b=e.getBBox();return b.x>=-0.1&&b.x+b.width<=700.1})')
  p.locator('#reset').click();p.locator('#perfect').click();assert '满耦合' in p.locator('#status').inner_text()
  p.locator('#M').fill('3');assert not p.locator('#stats b').count() and '待重算' in p.locator('#status').inner_text()
  for id,x in [('L1',''),('L2','.0009'),('M','14.142135624'),('i1','1001')]:
   p.locator('#reset').click();p.locator('#'+id).fill(x);p.locator('#solve').click();assert not p.locator('#stats b').count()
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req),(p.evaluate('document.documentElement.scrollWidth'),err,req);p.screenshot(path=str(dst/f'P259-{width}.png'),full_page=True);print(width,'checked 18 independent quadratic-energy cases, true PSD status, stale, offline')
 b.close();print('DEFECTS',defects);assert not defects
