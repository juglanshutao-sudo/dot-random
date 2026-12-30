import os
from pathlib import Path
from decimal import Decimal as D,getcontext
import hashlib,random,math,subprocess
from playwright.sync_api import sync_playwright
getcontext().prec=60
src=(Path(__file__).resolve().parents[4]/'p178-spring-branches/index.html');dst=Path(__file__).parent
assert hashlib.sha256(src.read_bytes()).hexdigest()=='95932d1d6eb9c27f7876ddf06b26f273157b1b496518cb9bb1fb50f85905700c'
# Nodal equilibrium independent: terminal displacements imposed; assemble global stiffness matrix, Gaussian elimination.
def oracle(mode,kk,x):
 k=[D(str(z)) for z in kk];x=D(str(x))
 edges={'series':[(0,2),(2,3),(3,4),(4,1)],'parallel':[(0,1)]*4,'mixed':[(0,2),(2,1),(0,3),(3,1)]}[mode]
 n=max(max(e) for e in edges)+1
 K=[[D(0) for j in range(n)] for i in range(n)]
 for (a,b),v in zip(edges,k):
  K[a][a]+=v;K[b][b]+=v;K[a][b]-=v;K[b][a]-=v
 def calc(t):
  rhs=[[-K[i][1]*t,*K[i][2:]] for i in range(2,n)];m=n-2
  for i in range(m):
   z=rhs[i][i+1];rhs[i]=[v/z for v in rhs[i]]
   for j in range(m):
    if j!=i:
     z=rhs[j][i+1];rhs[j]=[a-z*b for a,b in zip(rhs[j],rhs[i])]
  u=[D(0),t]+[r[0] for r in rhs]
  data=[]
  for (a,b),v in zip(edges,k):
   d=u[b]-u[a];data.append([v*d,d,v*d*d/2])
  return sum(K[1][j]*u[j] for j in range(n)),data
 f,rows=calc(x);eq,_=calc(D(1));return [eq,f,sum(z[2] for z in rows)],rows
def cmp(a,b): assert math.isclose(float(a),float(b),rel_tol=5.1e-7,abs_tol=1e-10),(a,b)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(178);cases=[([100,200,300,400],0),([.1,100000,100000,.1],-100),([1.1,7.9,13,19],100),([.1,.1,.1,.1],.001)]+[([round(10**rng.uniform(-.9,4.9),5) for j in range(4)],round(rng.uniform(-100,100),6)) for i in range(4)]
  for mode in ['series','mixed','parallel']:
   p.locator('#mode').select_option(mode)
   for k,x in cases:
    for i,v in enumerate(k):p.locator('#k'+str(i+1)).fill(str(v))
    p.locator('#x').fill(str(x));p.locator('#solve').click()
    sm,rows=oracle(mode,k,x)
    for a,z in zip(p.locator('#stats b').all_inner_texts(),sm):cmp(a,z)
    for i,z in enumerate(rows):
     actual=p.locator('#result tr').nth(i).locator('td').all_inner_texts()[1:];assert len(actual)==3
     for a,c in zip(actual,z):cmp(a,c)
    assert p.locator('#diagram polyline').count()==4
  p.locator("#reset").click();p.locator("#x").fill("1");assert not p.locator("#stats b").count() and not p.locator("#result tr").count() and "待重算" in p.locator("#status").inner_text()
  p.locator("#solve").click();assert p.locator("#result tr").count()==4
  for id,v in [('k1',''),('k2','0.099'),('k3','100001'),('x','100.1')]:
   p.locator('#reset').click();p.locator('#'+id).fill(v);p.locator('#solve').click();assert p.locator('#result tr').count()==0 and not p.locator('#stats b').count()
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req)
  p.screenshot(path=str(dst/f'P178-{width}.png'),full_page=True);print(width,'PASS 24 Decimal nodal equilibrium cases, all topology tables, invalid, offline');p.close()
 b.close()
