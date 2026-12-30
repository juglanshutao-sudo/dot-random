from pathlib import Path
import hashlib,math,random,mpmath as mp
from playwright.sync_api import sync_playwright
mp.mp.dps=70
dst=Path(__file__).parent;src=dst/'P226-v0.1.2-input.html'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='64b2343177ab92edd079d29a59d1e813c5cf752636c4f1d84cd062a11c4a9bc2'
def oracle(v):
 B,L,P,e=map(lambda z:mp.mpf(str(z)),v)
 # Independently solve force and moment via integration of a+bx over full rectangle; for partial contact centroid triangle offset B/2-w/3.
 A=mp.matrix([[L*B,0],[0,L*B**3/12]]);a,b=mp.lu_solve(A,mp.matrix([P,P*e]))
 q=[a-b*B/2,a+b*B/2]
 if abs(e)>=B/2:return 'none',[None]*3,[*q,None,None,P*e]
 if abs(e)<=B/6:s='full';left,right=q;w=B;g=lambda x:a+b*x;F=L*mp.quad(g,[-B/2,B/2]);M=L*mp.quad(lambda x:g(x)*x,[-B/2,B/2])
 else:
  s='partial';w=3*(B/2-abs(e));peak=2*P/(L*w);left,right=[0,peak] if e>0 else [peak,0];sg=1 if e>0 else -1
  F=L*mp.quad(lambda r:peak*r/w,[0,w]);M=L*mp.quad(lambda r:sg*(B/2-w+r)*peak*r/w,[0,w])
 return s,[left,right,w],[*q,F,M,P*e]
def close(a,z):
 if z is None:return a=='—'
 return math.isclose(float(a),float(z),rel_tol=5.1e-7,abs_tol=1e-8)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);defects=[]
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(226);cases=[[3,2,600,.35],[3,2,600,0],[3,2,600,1],[3,2,600,-1],[.1,.1,.01,.05],[20,20,100000,10],[.6,1,100,.1],[.6,1,100,-.1],[.6,1,100,.10000000001],[.6,1,100,.09999999999],[.3,1,100,.05],[3,3,100,-1.6]]+[[round(rng.uniform(.1,20),4),round(rng.uniform(.1,20),4),round(rng.uniform(.01,100000),5),round(rng.uniform(-20,20),4)] for i in range(8)]
  for v in cases:
   for id,x in zip(['B','L','P','e'],v):p.locator('#'+id).fill(str(x))
   p.locator('#solve').click();s,t,u=oracle(v);status=p.locator('#status').inner_text();got='none' if '无有限' in status else 'partial' if '部分接触' in status else 'full'
   if got!=s:defects.append((width,v,'mode',got,s))
   for a,z in zip(p.locator('#stats b').all_inner_texts(),t):
    if not close(a,z):defects.append((width,v,'stat',a,str(z)))
   for j,z in enumerate(u):
    a=p.locator('#result tr').nth(j).locator('td').last.inner_text()
    if not close(a,z):defects.append((width,v,'table',a,str(z)))
  for e in [-20,20,-19.123456789,19.123456789]:
   p.locator("#B").fill(".1");p.locator("#e").fill(str(e));p.locator("#solve").click();assert p.locator("#diagram text").evaluate_all("(a)=>a.every(e=>{let b=e.getBBox();return b.x>=-0.1&&b.x+b.width<=700.1})")
  p.locator('#partial').click();assert '部分接触' in p.locator('#status').inner_text()
  p.locator('#e').fill('0');assert not p.locator('#stats b').count() and '待重算' in p.locator('#status').inner_text()
  for id,x in [('B',''),('L','.09'),('P','100001'),('e','20.1')]:
   p.locator('#reset').click();p.locator('#'+id).fill(x);p.locator('#solve').click();assert not p.locator('#stats b').count()
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req);p.screenshot(path=str(dst/f'P226-{width}.png'),full_page=True);print(width,'checked 20 integration/centroid cases, boundary, stale, offline')
 b.close()
 print('DEFECTS',defects);assert not defects
