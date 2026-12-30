import os
from decimal import Decimal as D,getcontext
from pathlib import Path
import hashlib,math,random,re
from playwright.sync_api import sync_playwright
getcontext().prec=70
src=(Path(__file__).resolve().parents[4]/'p195-star-delta/index.html');dst=Path(__file__).parent
assert hashlib.sha256(src.read_bytes()).hexdigest()=='ddac8e3b8fa35ebe88b3a831d7a6c7a86b5d76528b325a30502090795f2b09b0'
# Solve nodal conductance of the SOURCE network, not converting using Y/Delta formula. For open test, inject 1 A at positive port, ground negative port.
def nodal(mode,r,v=None,port=None):
 r=list(map(lambda z:D(str(z)),r));edges=[(0,3),(1,3),(2,3)] if mode=='Y' else [(0,1),(1,2),(2,0)]
 n=4 if mode=='Y' else 3;G=[[D(0)]*n for _ in range(n)]
 for (i,j),R in zip(edges,r):
  g=1/R;G[i][i]+=g;G[j][j]+=g;G[i][j]-=g;G[j][i]-=g
 fixed=dict(enumerate(map(lambda z:D(str(z)),v))) if v is not None else {port[1]:D(0)}
 unknown=[i for i in range(n) if i not in fixed];cur=[D(0)]*n
 if port:cur[port[0]]=D(1)
 A=[[G[i][j] for j in unknown]+[cur[i]-sum(G[i][j]*u for j,u in fixed.items())] for i in unknown]
 for i in range(len(A)):
  z=A[i][i];A[i]=[x/z for x in A[i]]
  for j in range(len(A)):
   if i!=j:
    z=A[j][i];A[j]=[x-z*y for x,y in zip(A[j],A[i])]
 u=[fixed[i] if i in fixed else A[unknown.index(i)][-1] for i in range(n)]
 return u[port[0]] if port else [sum(g*z for g,z in zip(row,u)) for row in G[:3]]
def oracle(mode,r,v):return [nodal(mode,r,port=e) for e in [(0,1),(1,2),(2,0)]],nodal(mode,r,v=v)
def close(a,z):return math.isclose(float(a),float(z),rel_tol=5.1e-7,abs_tol=1e-9)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);defects=[]
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(195);cases=[([10,20,30],[3,0,-2]),([.01,.01,1e6],[100,100,99]),([.01,1e6,.01],[100,99,100]),([.01,.01,1e6],[100,100,100]),([1,2,3],[0,0,0]),([.01,1e6,1e6],[-100,100,-100])]+[([round(10**rng.uniform(-1.9,5.9),6) for j in range(3)],[round(rng.uniform(-100,100),4) for j in range(3)]) for i in range(6)]
  for mode in ('Y','D'):
   p.locator('#mode').select_option(mode)
   for r,v in cases:
    for id,x in zip(['r1','r2','r3','v1','v2','v3'],r+v):p.locator('#'+id).fill(str(x))
    p.locator('#solve').click();pairs,cur=oracle(mode,r,v)
    for id,vs in [('result',pairs),('currents',cur)]:
     for j,want in enumerate(vs):
      pp=p.locator(f'#{id} tr').nth(j).locator('td').all_inner_texts();assert len(pp)==4
      for which,actual in zip(['Y','D'],pp[1:3]):
       if id=="currents" and v[0]==v[1]==v[2]:assert float(actual)==0
       if not close(actual,want):defects.append((width,mode,r,v,id,j,which,actual,str(want)))
    assert p.locator('#diagram rect').count()==6
  p.locator('#r1').fill('7');assert not p.locator('#currents tr').count() and '待重算' in p.locator('#status').inner_text()
  for id,x in [('r1',''),('r2','0.009'),('r3','1000001'),('v1','100.1')]:
   p.locator('#reset').click();p.locator('#'+id).fill(x);p.locator('#solve').click();assert not p.locator('#currents tr').count()
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req);p.screenshot(path=str(dst/f'P195-{width}.png'),full_page=True);print(width,'checked 24 independent nodal solutions and open-port equivalent resistances; invalid, stale, offline pass')
 b.close()
 print('DEFECTS',len(defects));print(*defects[:20],sep='\n');assert not defects
