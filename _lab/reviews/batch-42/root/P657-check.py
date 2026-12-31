from pathlib import Path
import os,sys,json,hashlib,math,random,subprocess,numpy as np,mpmath as mp
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p657-pendulum-amplitude-period'
mp.mp.dps=60
def ref(a):
 # AGM period ratio from exact identity K(k)=pi/(2 AGM(1,sqrt(1-k²))).
 return float(1/mp.agm(1,mp.cos(mp.mpf(str(a))*mp.pi/360)))
def check(r):
 a,N=r['a'],r['N'];t=math.radians(a);k=math.sin(t/2);x=np.linspace(0,math.pi/2,N+1)
 # Composite Simpson implemented as difference of independently evaluated trapezoid grids.
 f=1/np.sqrt(1-k*k*np.sin(x)**2);h=math.pi/(2*N)
 tn=h*(np.sum(f[1:-1])+.5*(f[0]+f[-1]));tn2=2*h*(np.sum(f[2:-1:2])+.5*(f[0]+f[-1]));s=(4*tn-tn2)*2/(3*math.pi)
 exact=ref(a);assert abs(s-r['exact'])<2e-10
 assert abs(r['s2']-(1+t*t/16))<1e-12 and abs(r['s4']-(1+t*t/16+11*t**4/3072))<1e-12 and abs(r['s6']-(1+t*t/16+11*t**4/3072+173*t**6/737280))<1e-12
 assert 1<=r['s2']<=r['s4']<=r['s6']<=exact+1e-12
 return abs(r['exact']-exact)
data=json.loads((p/'evidence/experiment.json').read_text());err={}
for r in data:err[r['N']]=max(err.get(r['N'],0),check(r))
rng=random.Random(657);a=[0,179.5]+[rng.uniform(0,179.5) for _ in range(48)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(a=>M.calc(a,4096))))"],cwd=p,input=json.dumps(a),text=True))
mx=max(check(r) for r in out);assert mx<1e-7,(mx,err)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();e=[];t.on('pageerror',lambda e0:e.append(str(e0)));t.goto((p/'index.html').as_uri());t.locator('#a').fill('175');t.locator('#N').select_option('1024');assert not t.locator('#metrics b').count();t.locator('#solve').click();assert abs(float(t.locator('#metrics b').nth(1).inner_text())-ref(175))<5e-6;t.locator('#a').fill('180');t.locator('#solve').click();assert not t.locator('#metrics b').count() and not e and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(out),'fresh independent high precision AGM, Simpson as trapezoid extrapolation, coarse max errors',err,'fine max',mx,'dual browser PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
