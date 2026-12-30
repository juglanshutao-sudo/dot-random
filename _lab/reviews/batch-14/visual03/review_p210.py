import os
from pathlib import Path
import hashlib,math,random,mpmath as mp
from playwright.sync_api import sync_playwright
mp.mp.dps=70
src=(Path(__file__).resolve().parents[4]/'p210-plane-constraint/index.html');dst=Path(__file__).parent
assert hashlib.sha256(src.read_bytes()).hexdigest()=='7ae32b6cc8d8d72890de27c567baf1fbf72d07d6bdef6c8f73abdd11492d9d4e'
def oracle(v):
 E,nu,ex,ey,gam=map(lambda z:mp.mpf(str(z)),v); E*=1000
 # Direct inversion of isotropic compliance normal tensor; engineering shear compliance.
 S=mp.matrix([[1/E,-nu/E,-nu/E],[-nu/E,1/E,-nu/E],[-nu/E,-nu/E,1/E]])
 G=1/(2*(1+nu)/E)
 def solve(e1,e2,g,stress):
  if stress:
   a=mp.lu_solve(S[:2,:2],mp.matrix([e1,e2]));s=[a[0],a[1],mp.mpf(0)];ez=sum(S[2,i]*s[i] for i in range(3))
  else:
   s=list(mp.lu_solve(S,mp.matrix([e1,e2,0])));ez=mp.mpf(0)
  tau=G*g;W=(s[0]*e1+s[1]*e2+s[2]*ez+tau*g)/2
  return [*s,tau,ez*1e6,W]
 ans=[];mat=[]
 for stress in [True,False]:
  ans.append(solve(ex/1e6,ey/1e6,gam/1e6,stress))
  cols=[solve(*[int(i==j) for i in range(3)],stress) for j in range(3)]
  mat.append([[cols[j][i] for j in range(3)] for i in [0,1,3]])
 return ans,mat
def close(a,z):assert math.isclose(float(a),float(z),rel_tol=5.1e-7,abs_tol=1e-9),(a,z)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(210);cases=[[200,.3,1000,-200,500],[.1,-.95,-5000,5000,5000],[1000,.49,5000,5000,-5000],[200,0,0,0,1000],[200,-.5,1000,1000,0],[200,.3,0,0,0]]+[[round(10**rng.uniform(-.9,2.9),5),round(rng.uniform(-.94,.48),5),*[round(rng.uniform(-5000,5000),4) for i in range(3)]] for j in range(10)]
  for v in cases:
   for id,x in zip(['E','nu','ex','ey','gam'],v):p.locator('#'+id).fill(str(x))
   p.locator('#solve').click();ans,mat=oracle(v)
   for i in range(6):
    pp=p.locator('#result tr').nth(i).locator('td').all_inner_texts()
    for a,z in zip(pp[1:],(ans[0][i],ans[1][i])):close(a,z)
   for j in range(2):
    tbl=p.locator('#mat table').nth(j)
    for i in range(3):
     for a,z in zip(tbl.locator('tr').nth(i).locator('td').all_inner_texts(),mat[j][i]):close(a,z)
  p.locator('#shear').click();rows=p.locator('#result tr').all_inner_texts();assert all(float(p.locator('#result tr').nth(i).locator('td').last.inner_text())==0 for i in [0,1,2])
  p.locator('#ex').fill('11');assert not p.locator('#result tr').count() and '待重算' in p.locator('#status').inner_text()
  for id,x in [('E',''),('nu','.5'),('E','.09'),('gam','5001')]:
   p.locator('#reset').click();p.locator('#'+id).fill(x);p.locator('#solve').click();assert not p.locator('#result tr').count()
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req);p.screenshot(path=str(dst/f'P210-{width}.png'),full_page=True);print(width,'PASS 16 independent direct compliance solves + 2x3x3 matrices, pure shear, boundaries, stale, offline')
 b.close()
