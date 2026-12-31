from pathlib import Path
import os,sys,json,hashlib,math,random,subprocess,numpy as np
from scipy.special import j0,j1
from scipy.optimize import brentq
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p689-airy-radial-quadrature'
def ref(q,n):
 radii=(np.arange(n)+.5)/n;return 1 if q==0 else float(2*j1(q)/q),float(2*np.dot(radii,j0(q*radii))/n)
def verify(q,n,a):
 x,y=ref(q,n);d=max(abs(x-a['a']),abs(y-a['b']),abs(x*x-a['I']),abs(y*y-a['J']));assert d<2e-9,(q,n,d);return d
data=json.loads((p/'evidence/experiment.json').read_text());maxd=0;groups=[]
for r in data:
 n=r['n'];ma=mi=0
 for a in r['data']:
  maxd=max(maxd,verify(a['q'],n,a));x,y=ref(a['q'],n);ma=max(ma,abs(x-y));mi=max(mi,abs(x*x-y*y))
 z=brentq(lambda q:ref(q,n)[1],3,5,xtol=1e-14);assert abs(z-r['root'])<1e-10 and abs(r['maxA']-ma)<2e-9 and abs(r['maxI']-mi)<2e-9;groups.append((n,ma,mi,z))
rng=random.Random(689);cases=[dict(q=rng.uniform(0,16),n=rng.choice([8,16,32,64,128])) for _ in range(100)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>M.calc(c.q,c.n))))"],cwd=p,input=json.dumps(cases),text=True))
for c,r in zip(cases,out):maxd=max(maxd,verify(c['q'],c['n'],r))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#q').fill('0');t.locator('#n').select_option('128');assert not t.locator('#rows tr').count();t.locator('#solve').click();assert float(t.locator('#metrics b').first.inner_text())==1 and float(t.locator('#metrics b').nth(1).inner_text())==1
  assert abs(float(t.locator('#rows tr').last.locator('td').last.inner_text())-groups[-1][-1])<1e-6
  t.locator('#q').fill('17');t.locator('#solve').click();assert not t.locator('#metrics b').count() and not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(sum(len(r['data']) for r in data),'archived +',len(out),'fresh independent SciPy Bessel and brent roots, max discrepancy',maxd,'error groups',groups,'dual width PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
