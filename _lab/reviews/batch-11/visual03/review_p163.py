from pathlib import Path
from decimal import Decimal as D, getcontext
from playwright.sync_api import sync_playwright
import hashlib,math,random,os
getcontext().prec=70
source=(Path(__file__).resolve().parents[4]/'p163-wheatstone-sense/index.html')
out=Path(__file__).parent
assert hashlib.sha256(source.read_bytes()).hexdigest()=='1ee76a0fe7206eef57c38611d07c38487665a76472d003e771401f6f1b722df4'
def oracle(v,a,b,c,d,x):
 v,a,b,c,d,x=map(lambda z:D(str(z)),(v,a,b,c,d,x)); e=d*(1+x/100)
 l=v/(1+a/b);r=v/(1+c/e);r0=v/(1+c/d); s=-v/(c*(1+d/c)**2)
 return [l,r,l-r,e],[l-r0,b*c/a,s,r0-r,s*(e-d),(r0-r)-s*(e-d)]
def check(p,vals):
 for id,val in zip(['Vs','R1','R2','R3','R4','pct'],vals):p.locator('#'+id).fill(str(val))
 p.locator('#solve').click()
 expected=oracle(*vals)
 for id,wants in zip(['stats','checks'],expected):
  actual=[float(x) for x in p.locator('#'+id+' b').all_inner_texts()]
  assert len(actual)==len(wants)
  for got,want in zip(actual,wants):
   assert math.isclose(got,float(want),rel_tol=5.1e-6,abs_tol=1e-12),(vals,id,got,want)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 defects=[]
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900})
  req=[];errs=[];p.on('request',lambda r:req.append(r.url));p.on('pageerror',lambda e:errs.append(str(e)))
  p.route('http**',lambda r:r.abort())
  p.goto(source.as_uri())
  vals=[(5,100,100,100,100,1),(0,7,11,19,23,-50),(30,.1,1e6,1e6,.1,100),(15,300,30,20,900,-12.3),(9,7.3,2.7,53,32,0)]
  rng=random.Random(163)
  vals+= [(round(rng.uniform(.1,30),3),*[round(10**rng.uniform(-.9,5.9),5) for i in range(4)],round(rng.uniform(-50,100),1)) for j in range(15)]
  for val in vals:check(p,val)
  for v,a,c,d in [(5,3,7.9,7),(5,120,100,100)]:
   for id,val in zip(['Vs','R1','R2','R3','pct'],[v,a,c,d,0]):p.locator('#'+id).fill(str(val))
   p.locator('#balance').click()
   status=p.locator('#status').inner_text(); actual=float(p.locator('#checks b').first.inner_text())
   assert abs(actual)<1e-12
   if '基准平衡' not in status: defects.append((width,'balance action',a,c,d,status,actual))
  p.locator('#R4').fill('83.33333333343333');p.locator('#solve').click();assert '基准非零' in p.locator('#status').inner_text()
  check(p,(5,100,100,100,100,0.03));assert abs(float(p.locator('#slider').input_value())-0.03)<1e-12
  for id,n in [('R1',''),('R2','0.09'),('R3','1000001'),('Vs','30.1'),('pct','100.1')]:
   p.locator('#reset').click();p.locator('#'+id).fill(n);p.locator('#solve').click();assert p.locator('#slider').is_disabled() and not p.locator('#stats b').count()
  p.locator('#reset').click()
  p.locator('#slider').fill('-50')
  assert math.isclose(float(p.locator('#stats b').nth(2).inner_text()),5/6,rel_tol=6e-6)
  p.locator('#reset').click()
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.screenshot(path=str(out/f'P163-{width}.png'),full_page=True)
  assert not errs and all(a.startswith(('file:','data:','blob:')) for a in req)
  print(f'{width}px: 20 independent Decimal cases, balance, invalid/stale, slider, offline, responsive PASS')
  p.close()
 b.close()
 print('DEFECTS',defects)
 assert not defects
