from pathlib import Path
import os,math,json,subprocess,hashlib
from fractions import Fraction as F
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p212-floating-block')
sha='3fac873b0a6c2a45324d2a73f18832224c07a233d704ba99d4829ea3cee20037'
assert hashlib.sha256((p/'index.html').read_bytes()).hexdigest()==sha
assert json.loads((p/'project.json').read_text())['version']=='0.1.0'
def oracle(case):
 L,W,H,rb,rf,m,A,h,h0=map(lambda x:F(str(x)),case)
 g=F('9.81');V=L*W*H;mass=rb*V+m;req=mass/rf;net=(rf*V-mass)*g
 r={'V':V,'m':mass,'weight':mass*g,'full':rf*V*g,'required':req,'frac':req/V,'netFull':net}
 if req>V:r.update(mode='sink',draft=None,displaced=None,level=None,overflow=None,clearance=None);return r
 draft=req/(L*W)
 # volume conservation: liquid initial A*h0 = final A*level - displaced + spill
 level=min(h,h0+req/A);spill=A*h0-(A*level-req);gap=level-draft
 r.update(mode='outside' if gap<0 else 'neutral' if req==V else 'float',draft=draft,displaced=req,level=level,overflow=spill,clearance=gap)
 return r
cases=[(L,W,H,rb,rf,load,A,tank,initial) for L,W,H,A in [(1,1,1,4),(2,.4,.8,1.2),(.01,.01,.01,.001),(4,5,3,40)] for rb,rf,load in [(500,1000,0),(1000,1000,0),(1500,1000,0),(500,1000,100),(1,30000,0)] for tank,initial in [(1.5,1.4),(.2,.02),(10,4),(1.5,1.5)]]
js="const M=require("+json.dumps(str(p/'model.js'))+");let cases=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(cases.map(c=>M.solve(...c))));"
res=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
counts={}
for c,r in zip(cases,res):
 o=oracle(c)
 for k,v in o.items():
  if v is None or isinstance(v,str):assert r[k]==v,(c,k,r[k],v)
  else:assert math.isclose(r[k],float(v),rel_tol=1e-10,abs_tol=1e-8),(c,k,r[k],float(v))
 counts[r['mode']]=counts.get(r['mode'],0)+1
print('PASS',len(cases),'Fraction Archimedes and liquid conservation cases',counts)
with sync_playwright() as play:
 b=play.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  q=b.new_page(viewport={'width':width,'height':900},offline=True);errs=[];req=[]
  q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
  for c in [(1,1,1,500,1000,100,4,1.5,1.4),(1,1,1,1000,1000,0,4,2,1),(1,1,1,500,1000,0,4,.2,.02),(1,1,1,1600,1000,0,4,1.5,1.4),(2,.4,.8,500,1000,0,1.2,2,.5)]:
   o=oracle(c)
   for k,v in zip(['L','W','H','rhob','rhof','load','A','tankH','h0'],c):q.locator('#'+k).fill(str(v))
   q.locator('#solve').click()
   for tr,k in zip(q.locator('#result tr').all(),['netFull','displaced','draft','level','overflow','clearance']):
    val=tr.locator('td').nth(1).inner_text();assert val=='—' if o[k] is None else math.isclose(float(val),float(o[k]),rel_tol=1e-6,abs_tol=1e-7)
   assert {'sink':'不足','float':'漂浮','outside':'超出模型','neutral':'中性'}[o['mode']] in q.locator('#status').inner_text()
  q.locator('#A').fill('0');assert not q.locator('#result tr').count();q.locator('#solve').click();assert not q.locator('#stats b').count()
  q.locator('#reset').click()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs and all(x.startswith(('file:','blob:','data:')) for x in req)
  q.screenshot(path=str(Path(__file__).parent/f'P212-{width}.png'),full_page=True);q.close();print(width,'PASS physical states, overflow, invalid/stale, offline')
 b.close()
