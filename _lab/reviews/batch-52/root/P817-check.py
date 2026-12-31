from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p817-kirchhoff-variable-conduction'
rng=random.Random(817)
cases=[dict(b=rng.uniform(-.8,3),n=rng.choice([4,8,16,32,64,128]),x=rng.random()) for _ in range(80)]+[dict(b=b,n=n,x=.37) for b in [-.8,0,3] for n in [4,8,16,32,64,128]]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mx=0;mr=0;worst=0;limits={}
for c,a in zip(cases,out):
 b,n,x=[c[k] for k in ('b','n','x')];k=lambda t:1+b*t;total=quad(k,0,1)[0]
 def inv(s):
  if s==0 or s==1:return s
  return brentq(lambda t:quad(k,0,t)[0]-s*total,0,1,xtol=1e-14)
 exact=np.array([inv(i/n) for i in range(n+1)]);nodes=np.array(a['nodes']);flux=n*np.diff(nodes)/(0.5*(1/np.array([k(t) for t in nodes[:-1]])+1/np.array([k(t) for t in nodes[1:]])));approx=np.interp(x,np.linspace(0,1,n+1),nodes)
 assert np.all(np.diff(nodes)>0) and abs(nodes[0])<1e-13 and abs(nodes[-1]-1)<1e-13
 mx=max(mx,abs(inv(x)-a['values'][0]),abs(approx-a['values'][1]),abs(total-a['values'][2]),abs(flux.mean()-a['values'][3]))
 e=float(abs(nodes-exact).max());worst=max(worst,e);mr=max(mr,float(np.ptp(flux)));assert abs(e-a['rows'][0][1])<1e-10 and np.ptp(flux)<1e-9
 if b in [-.8,0,3]:limits[(b,n)]=e
assert mx<1e-10 and worst>1e-3 and limits[(-.8,128)]<limits[(-.8,4)]/100 and limits[(3,128)]<limits[(3,4)]/100 and limits[(0,128)]<1e-12
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=B.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for k,v in [('b','0'),('n','8'),('x','0.37')]:t.locator('#'+k).fill(v)
  t.locator('#solve').click();m=[float(z) for z in t.locator('#metrics b').all_inner_texts()];assert np.allclose(m,[.37,.37,1,1],atol=1e-7)
  t.locator('#b').fill('3');t.locator('#solve').click();m=[float(z) for z in t.locator('#metrics b').all_inner_texts()];assert m[0]>.37 and m[2]==2.5
  t.locator('#n').fill('3');t.locator('#solve').click();assert not t.locator('#metrics b').count()
  t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 B.close()
print(len(cases),'fresh independent quadrature+Brent inversion and discrete resistance flux residual; max discrepancy',mx,'flux peak-to-peak',mr,'coarse grid max T error',worst,'b=-.8 4/128 error',limits[(-.8,4)],limits[(-.8,128)],'b=3 4/128 error',limits[(3,4)],limits[(3,128)],'actual dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
