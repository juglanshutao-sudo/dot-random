from pathlib import Path
import sys,json,subprocess,os,hashlib,math,numpy as np
from scipy.special import ellipk,ellipe
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p609-offaxis-loop-quadrature'
def analytic(r,z):
 if r==0:return np.array([0,2*math.pi/(1+z*z)**1.5,0])
 a=(1+r)**2+z*z;d=(1-r)**2+z*z;m=4*r/a;K=ellipk(m);E=ellipe(m)
 return np.array([2*z/(r*math.sqrt(a))*(-K+(1+r*r+z*z)*E/d),2/math.sqrt(a)*(K+(1-r*r-z*z)*E/d),0])
def mid(r,z,n):
 th=(np.arange(n)+.5)*2*np.pi/n;pos=np.column_stack([np.cos(th),np.sin(th),np.zeros(n)]);t=np.column_stack([-np.sin(th),np.cos(th),np.zeros(n)]);dr=np.array([r,0,z])-pos
 x=np.sum(np.cross(t,dr)/np.linalg.norm(dr,axis=1)[:,None]**3,axis=0)*2*np.pi/n
 return x[[0,2,1]]
def check(d):
 r,z,n=d['rho'],d['z'],d['N'];v=np.array([d['br'],d['bz'],d['by']]);ref=analytic(r,z);m=mid(r,z,n)
 assert np.max(np.abs(v-m))<2e-10,(d,v,m);err=np.linalg.norm(v-ref)
 if 'refBr' in d:assert np.linalg.norm(np.array([d['refBr'],d['refBz'],0])-ref)<2e-10
 return err
data=json.loads((p/'evidence/experiment.json').read_text())
cases=[[r,z,n] for r,z in [(0,1.7),(.6,-.5),(.9,.12),(1.15,.1),(1.8,-2.3),(3,0)] for n in [16,64,256,1024,16384]]
out=json.loads(subprocess.check_output(['node','-e',"const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>m.calc(...c))))"],cwd=p,input=json.dumps(cases),text=True))
stats={}
for d in data+out:stats[d['N']]=max(stats.get(d['N'],0),check(d))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#rho').fill('0');t.locator('#z').fill('0');assert '等待' in t.locator('#status').inner_text();t.locator('#solve').click();assert abs(float(t.locator('#metrics b').nth(1).inner_text())-2*math.pi)<1e-5;t.locator('#rho').fill('1');t.locator('#solve').click();assert '过近' in t.locator('#status').inner_text();assert not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'recorded +',len(out),'fresh; independent vector cross product finite sums and elliptic closed form; max absolute error by N',stats,'dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
