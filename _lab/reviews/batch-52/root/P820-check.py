from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p820-planck-two-spectral-peaks'
rng=random.Random(820);cases=[dict(T=rng.uniform(200,10000),n=rng.choice([64,128,256,512,1024])) for _ in range(80)]+[dict(T=T,n=1024) for T in [200,5800,10000]]
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p))
# Independent maxima via direct bounded scalar minimization, not root of derivative.
a=minimize_scalar(lambda x:-x**3/math.expm1(x),bounds=(.1,12),method='bounded',options={'xatol':1e-12}).x;b=minimize_scalar(lambda x:-x**5/math.expm1(x),bounds=(.1,12),method='bounded',options={'xatol':1e-12}).x
h,k,c=6.62607015e-34,1.380649e-23,299792458;I=quad(lambda x:x**3/math.expm1(x),.001,40,epsabs=1e-12)[0];J=quad(lambda z:(math.exp(-z)**5/math.expm1(math.exp(-z)))*math.exp(z),math.log(1/40),math.log(1000),epsabs=1e-12)[0];den=math.pi**4/15;maxrel=maxquad=0
for x,r in zip(cases,res):
 T=x['T'];freq=a*k*T/h/1e12;lam=h*c/(b*k*T)*1e6;alt=c/(freq*1e12)*1e6;expected=[freq,lam,alt,b/a];maxrel=max(maxrel,max(abs(v-e)/abs(e) for v,e in zip(r['values'],expected)));assert max(abs(v-e)/abs(e) for v,e in zip(r['values'],expected))<1e-7
 maxquad=max(maxquad,abs(r['rows'][2][1]-I/den),abs(r['rows'][3][1]-J/den))
 assert abs(r['rows'][2][1]-I/den)<.005 and abs(r['rows'][3][1]-J/den)<.005 and abs(r['values'][3]-1)>.7
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#T').fill('5800');t.locator('#n').fill('1024');t.locator('#solve').click();v=[float(z) for z in t.locator('#metrics b').all_inner_texts()];assert abs(v[0]-340.9)<1 and abs(v[1]-.5)<.002 and v[2]>v[1]*1.7
  t.locator('#T').fill('2900');t.locator('#solve').click();u=[float(z) for z in t.locator('#metrics b').all_inner_texts()];assert abs(u[0]/v[0]-.5)<1e-5 and abs(u[1]/v[1]-2)<1e-5
  t.locator('#T').fill('0');t.locator('#solve').click();assert not t.locator('#metrics b').count()
  t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),'independent bounded spectral maximization and adaptive integration; relative peak error',maxrel,'max finite-grid quadrature error',maxquad,'peak ratio',b/a,'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
