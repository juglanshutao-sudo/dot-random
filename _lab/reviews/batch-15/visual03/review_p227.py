from pathlib import Path
import hashlib,math,random,re,mpmath as mp
from playwright.sync_api import sync_playwright
mp.mp.dps=100
dst=Path(__file__).parent;src=dst/'P227-v0.1.1-input.html'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='c167775d08c36b8141e9971eb7c41f060b1360aad97597db7c5ad12ebaf65cc2'
def oracle(v):
 C1,C2,R,f=map(lambda z:mp.mpf(str(z)),v);c1=C1*mp.mpf('1e-9');c2=C2*mp.mpf('1e-9');r=R*1000;w=2*mp.pi*f;j=mp.j
 # independent nodal admittance solve, compare actual branch voltage differences and conductance.
 Y1=j*w*c1;Y2=j*w*c2;YR=1/r;H=Y1/(Y1+Y2+YR);I1=Y1*(1-H);I2=Y2*H;IR=YR*H;fc=1/(2*mp.pi*r*(c1+c2));return [fc,abs(H),c1/(c1+c2)],H,[I1,I2,IR]
def close(a,z,atol=1e-12):assert math.isclose(float(a),float(z),rel_tol=5.1e-7,abs_tol=atol),(a,z)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);defects=[]
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(227);cases=[[10,30,100,100],[.01,.01,.01,0],[1e5,.01,1e6,1e9],[.01,1e5,.01,1e9],[.01,.01,.01,5e-324],[.01,.01,.01,1e-100],[1e5,1e5,1e6,0],[10,30,100,1e-6]]+[[round(10**rng.uniform(-1.9,4.9),5),round(10**rng.uniform(-1.9,4.9),5),round(10**rng.uniform(-1.9,5.9),5),round(10**rng.uniform(-4,9),8)] for i in range(10)]
  for v in cases:
   for id,x in zip(['C1','C2','R','f'],v):p.locator('#'+id).fill(str(x))
   p.locator('#solve').click();s,H,I=oracle(v)
   for a,z in zip(p.locator('#stats b').all_inner_texts(),s):
    if a=='下溢至0':assert v[3]==5e-324 and float(z)==0
    else:close(a,z)
   d=p.locator('#detail').inner_text()
   if v[3]==5e-324:assert "下溢" in p.locator("#status").inner_text()
   if v[3]==0:assert '无定义' in d
   else:
    m=re.search(r'H = ([^ ]+) \+ j\(([^)]+)\)；相位 ([^°]+)°',d);assert m,d
    for a,z in zip(m.groups()[:2],[mp.re(H),mp.im(H)]):close(a,z)
    if not math.isclose(float(m.group(3)),float(mp.arg(H)*180/mp.pi),rel_tol=5.1e-7,abs_tol=1e-10):defects.append((width,v,'phase',m.group(3),str(mp.arg(H)*180/mp.pi)))
   for i,z in enumerate(I):
    r=p.locator('#result tr').nth(i).locator('td').all_inner_texts()[1:]
    for a,k in zip(r,[mp.re(z),mp.im(z)]):close(a,k)
   assert p.locator('#phase polyline').count()==1
  p.locator('#dc').click();assert '无定义' in p.locator('#detail').inner_text()
  p.locator('#f').fill('2');assert not p.locator('#stats b').count() and '待重算' in p.locator('#status').inner_text()
  for id,x in [('C1',''),('C2','.009'),('R','1000001'),('f','1000000001')]:
   p.locator('#reset').click();p.locator('#'+id).fill(x);p.locator('#solve').click();assert not p.locator('#stats b').count()
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req);p.screenshot(path=str(dst/f'P227-{width}.png'),full_page=True);print(width,'checked 18 nodal complex admittance cases, DC, high/low, stale, offline')
 b.close()
 print('DEFECTS',defects);assert not defects
