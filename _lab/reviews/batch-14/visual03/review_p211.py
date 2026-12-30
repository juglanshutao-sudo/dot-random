import os
from pathlib import Path
import hashlib,math,random,re,mpmath as mp
from playwright.sync_api import sync_playwright
mp.mp.dps=70
src=(Path(__file__).resolve().parents[4]/'p211-twin-t-notch/index.html');dst=Path(__file__).parent
assert hashlib.sha256(src.read_bytes()).hexdigest()=='63316d7b1dfcb2d7b4bb2027612d13a1803f0c42a67a1c697229f1002f208ec1'
def oracle(v):
 R,C,x=map(lambda z:mp.mpf(str(z)),v);j=mp.j;y=j*x
 # normalized two T circuit: top center t, bottom center b, output o, input fixed 1V.
 G=mp.matrix([[2+2*y,0,-1],[0,2*y+2,-y],[-1,-y,1+y]]);rhs=mp.matrix([1,y,0]);H=mp.lu_solve(G,rhs)[2];f0=1/(2*mp.pi*R*1000*C*mp.mpf('1e-9'))
 return [f0,x*f0,abs(H)],H
def close(a,z,atol=1e-12):assert math.isclose(float(a),float(z),rel_tol=5.1e-7,abs_tol=atol),(a,z)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(211);cases=[[10,100,.5],[.01,.01,0],[1000,10000,1000],[10,100,1],[10,100,.99999999],[10,100,1.00000001],[10,100,.001],[10,100,2]]+[[round(10**rng.uniform(-1.9,2.9),5),round(10**rng.uniform(-1.9,3.9),5),round(10**rng.uniform(-3,3),8)] for i in range(10)]
  for v in cases:
   for id,x in zip(['R','C','x'],v):p.locator('#'+id).fill(str(x))
   p.locator('#solve').click();s,H=oracle(v)
   for a,z in zip(p.locator('#stats b').all_inner_texts(),s):close(a,z)
   d=p.locator('#detail').inner_text()
   if v[2]==1:assert '无定义' in d and '−∞ dB' in d and float(p.locator('#stats b').last.inner_text())==0 and not p.locator('#phase circle').count()
   else:
    m=re.search(r'H = ([^ ]+) \+ j\(([^)]+)\)；相位 ([^°]+)°；增益 ([^ ]+) dB',d);assert m,d
    for a,z in zip(m.groups(),[mp.re(H),mp.im(H),mp.arg(H)*180/mp.pi,20*mp.log10(abs(H))]):close(a,z)
   assert p.locator('#phase polyline').count()==2
  p.locator('#notch').click();assert '无定义' in p.locator('#detail').inner_text()
  p.locator('#x').fill('2');assert not p.locator('#stats b').count() and '待重算' in p.locator('#status').inner_text()
  for id,x in [('R',''),('R','.009'),('C','10001'),('x','1001')]:
   p.locator('#reset').click();p.locator('#'+id).fill(x);p.locator('#solve').click();assert not p.locator('#stats b').count()
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req);p.screenshot(path=str(dst/f'P211-{width}.png'),full_page=True);print(width,'PASS 18 independent complex nodal KCL, exact notch and both sides, separated phase graph, stale, offline')
 b.close()
