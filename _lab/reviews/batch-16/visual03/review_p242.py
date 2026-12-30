from pathlib import Path
import hashlib,math,random,mpmath as mp
from decimal import Decimal
from playwright.sync_api import sync_playwright
mp.mp.dps=70
dst=Path(__file__).parent;src=dst/'P242-v0.1.1-input.html'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='3d65ae53ae5b6811acfe8cead1b3518198bb97a5ee237039ccdfd59591c1c35b'
def oracle(v):
 Tc,Th,W=map(lambda z:mp.mpf(str(z)),v)
 # independent linear system: heat engine reversed, Qh-Qc=W and Qh/Th-Qc/Tc=0; solve unit work separately for COP
 A=mp.matrix([[-1,1],[-1/Tc,1/Th]])
 r,h=mp.lu_solve(A,mp.matrix([1,0]));Qc,Qh=mp.lu_solve(A,mp.matrix([W,0]));return [r,h,Th-Tc],[W,Qc,Qh,Qc/Tc,Qh/Th,0]
def close(a,z,atol=1e-9):return math.isclose(float(a),float(z),rel_tol=5.1e-7,abs_tol=atol)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);defects=[]
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(242);cases=[[270,300,2],[1,2000,1e6],[300,301,0],[300,300.000001,1],[1,1.000001,1],[1999.999999,2000,1e6],[1500,1500.000001,1],[1999.5,2000,0.01],[1,1.0000010001,1]]+[[round(a,5),round(b,5),round(rng.uniform(0,1e6),5)] for a,b in [sorted([rng.uniform(1,1999),rng.uniform(1,1999)]) for i in range(10)]]
  for v in cases:
   for id,x in zip(['Tc','Th','W'],v):p.locator('#'+id).fill(str(x))
   p.locator('#solve').click();s,t=oracle(v);got=p.locator('#stats b').all_inner_texts()
   if not got:defects.append((width,v,'rejected valid',p.locator('#status').inner_text()));continue
   for a,z in zip(got,s):
    if not close(a,z):defects.append((width,v,'stat',a,str(z)))
   assert p.locator("#diagram text").evaluate_all("(a)=>a.every(e=>{let b=e.getBBox();return b.x>=-0.1&&b.x+b.width<=700.1})")
   for j,z in enumerate(t):
    a=p.locator('#result tr').nth(j).locator('td').last.inner_text()
    if not close(a,z,atol=1e-8 if j<5 else max(1e-8,1e-14*float(t[2]))):defects.append((width,v,'table',j,a,str(z)))
  # exact genuine violation near machine rounding, and conventional invalid/empty
  for id,x in [('Tc',''),('W','1000001'),('Th','270'),('Th','270.00000099'),('Th','270.00000099999')]:
   p.locator('#reset').click();p.locator('#'+id).fill(x);p.locator('#solve').click()
   if p.locator('#stats b').count():defects.append((width,id,x,'invalid accepted'))
  p.locator('#reset').click();p.locator('#narrow').click();assert float(p.locator('#stats b').first.inner_text())==300
  p.locator('#W').fill('3');assert not p.locator('#stats b').count() and '待重算' in p.locator('#status').inner_text()
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req);p.screenshot(path=str(dst/f'P242-{width}.png'),full_page=True);print(width,'checked 19 independent reversible heat-balance systems, boundary, stale, offline')
 b.close()
 print('DEFECTS',defects);assert not defects
