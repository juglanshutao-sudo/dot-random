from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
from scipy.special import ellipk
from scipy.integrate import solve_ivp
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p801-duffing-period-bounded'
rng=random.Random(801)
cases=[dict(q=rng.uniform(-.95,3),n=rng.choice([32,64,256,512]),dt=rng.choice([.01,.025,.05,.1])) for _ in range(96)]+[dict(q=x,n=512,dt=.01) for x in [-.95,-.5,0,1,3]]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p))
maxquad=maxrk=maxref=0;perturb=0
for c,a in zip(cases,out):
 q=c['q'];alpha=1+q/2;period=4*ellipk(-q/(2*alpha))/math.sqrt(alpha)
 def zero(t,x):return x[0]
 zero.terminal=True;zero.direction=-1
 iv=solve_ivp(lambda t,x:[x[1],-x[0]-q*x[0]**3],(0,20),[1,0],events=zero,rtol=1e-11,atol=1e-12,method='DOP853')
 tnum=4*iv.t_events[0][0];maxref=max(maxref,abs(tnum-period));maxquad=max(maxquad,abs(a['values'][0]-period));maxrk=max(maxrk,abs(a['values'][1]-period));perturb=max(perturb,abs(a['values'][3]-period))
 assert abs(tnum-period)<1e-8 and abs(a['values'][0]-period)<1e-6 and abs(a['values'][1]-period)<.015
assert perturb>2
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for k,v in [('q','0'),('n','256'),('dt','0.01')]:t.locator('#'+k).fill(v)
  t.locator('#solve').click();m=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert abs(m[0]-2*math.pi)<1e-5 and abs(m[1]-2*math.pi)<1e-4
  t.locator('#q').fill('-0.95');t.locator('#solve').click();m=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert m[0]>10
  t.locator('#q').fill('-1');t.locator('#solve').click();assert not t.locator('#metrics b').count()
  t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'new independent scipy elliptic K and DOP853 cases; maximum reference mismatch',maxref,'Simpson',maxquad,'RK4 crossing',maxrk,'linear correction negative counterexample',perturb,'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
