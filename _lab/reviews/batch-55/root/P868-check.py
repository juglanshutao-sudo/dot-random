from pathlib import Path
import sys,os,json,random,subprocess,hashlib,math
from scipy.integrate import quad
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p868-clapeyron-vapor'
rng=random.Random(86855);cases=[dict(t=t,a=a,b=b) for t in [.7,1.,1.5] for a in [4.,12.,20.] for b in [-5.,0.,2.]]+[dict(t=rng.uniform(.7,1.5),a=rng.uniform(4,20),b=rng.uniform(-5,2)) for _ in range(146)]
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(v))))"],input=json.dumps(cases),text=True,cwd=p))
maxe=0
for v,r in zip(cases,res):
 t,a,b=[v[x] for x in ['t','a','b']]
 c=quad(lambda u:a/u**2,1,t,epsabs=1e-12)[0];g=quad(lambda u:(a+b*(u-1))/u**2,1,t,epsabs=1e-12)[0]
 assert abs(r['values'][0]-c)<1e-12 and abs(r['values'][1]-g)<1e-12 and abs(r['values'][2]-math.exp(g-c))<1e-12
 assert abs(r['rows'][2][1]-g)<2e-8 and abs(r['rows'][3][1]-abs(r['rows'][2][1]-g))<1e-12;maxe=max(maxe,abs(r['rows'][2][1]-g))
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda e:net.append(e.url) if e.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#t').fill('1');t.locator('#a').fill('12');t.locator('#b').fill('-3');t.locator('#solve').click();assert [float(x) for x in t.locator('#metrics article b').all_inner_texts()]==[0,0,1,12]
  t.locator('#t').fill('0');t.locator('#solve').click();assert t.locator('#metrics article').count()==0
  t.locator('#reset').click();assert t.locator('#metrics article').count()==4
  assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),'fresh independent adaptive quadratures and actual Simpson error max',maxe,'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
