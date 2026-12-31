from pathlib import Path
import sys,os,json,random,subprocess,hashlib,math,cmath
from scipy.integrate import quad
from scipy.special import j0
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p865-gaussian-optical-beam'
rng=random.Random(86555);cases=[{'z':z,'r':r} for z in [-5,-2,-.1,0,.1,2,5] for r in [0,.7,2.,4.]]+[dict(z=rng.uniform(-5,5),r=rng.uniform(0,4)) for _ in range(96)]
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(v))))"],input=json.dumps(cases),text=True,cwd=p))
errs=[];powererr=[]
for v,a in zip(cases,res):
 z,r=v['z'],v['r']
 def integr(k):return .5*k*math.exp(-k*k/4)*j0(k*r)*cmath.exp(-1j*z*k*k/4)
 U=complex(quad(lambda k:integr(k).real,0,20,epsabs=2e-12,limit=250)[0],quad(lambda k:integr(k).imag,0,20,epsabs=2e-12,limit=250)[0])
 amp=math.sqrt(a['rows'][0][1]);phase=a['rows'][1][1];got=amp*cmath.exp(1j*phase);e=abs(U-got);assert e<1e-10,(v,U,got,e);errs.append(e)
 w=a['values'][0];center=a['values'][1];power=quad(lambda x:4*x*center*math.exp(-2*x*x/(w*w)),0,math.inf)[0];powererr.append(abs(power-1));assert abs(power-1)<1e-10 and abs(a['rows'][2][1]-power)<1e-10
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda e:net.append(e.url) if e.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#z').fill('0');t.locator('#r').fill('1');t.locator('#solve').click();vals=[float(x) for x in t.locator('#metrics article b').all_inner_texts()];assert vals[:3]==[1.,1.,0.]
  t.locator('#z').fill('6');t.locator('#solve').click();assert t.locator('#metrics article').count()==0
  t.locator('#reset').click();assert t.locator('#metrics article').count()==4
  assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),'fresh direct radial angular-spectrum Hankel quadratures (not FFT), max complex field error',max(errs),'power integral max error',max(powererr),'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
