from pathlib import Path
import sys,json,subprocess,random,math,os,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p596-incline-static-threshold'
rng=random.Random(596);cases=[[rng.random()*75,rng.uniform(-90,90),rng.random()*3,rng.random()] for _ in range(250)]+[[0,90,1,.4],[30,60,1,.5],[30,0,0,math.tan(math.pi/6)],[0,0,0,0],[0,90,2,1],[0,0,2,.1]]
out=json.loads(subprocess.check_output(['node','-e',"const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>m.calc(...c))))"],cwd=p,input=json.dumps(cases),text=True))
mx=0;counts={}
for (theta,alpha,F,mu),d in zip(cases,out):
 t=math.radians(theta);a=math.radians(alpha);u=(math.cos(t),math.sin(t));v=(-u[1],u[0]);force=(F*math.cos(t+a),F*math.sin(t+a)-1)
 N=-sum(x*y for x,y in zip(force,v));f=-sum(x*y for x,y in zip(force,u));cap=mu*max(0,N);eps=1e-10
 kind='脱离接触' if N<-eps else '零法向中性极限' if abs(N)<=eps and abs(f)<=eps else ('下滑趋势' if f>0 else '上滑趋势') if abs(f)>cap+eps else '静摩擦临界' if abs(abs(f)-cap)<=eps else '静止可行'
 assert kind==d['kind'],(theta,alpha,F,mu,kind,d)
 mx=max(mx,abs(N-d['N']),abs(f-d['need']));assert abs(N-d['N'])<1e-12 and abs(f-d['need'])<1e-12
 counts[kind]=counts.get(kind,0)+1
 if d['actual'] is not None:assert max(abs(force[i]+u[i]*d['actual']+v[i]*N) for i in (0,1))<1e-12 and abs(d['actual'])<=cap+eps
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#theta').fill('0');t.locator('#alpha').fill('90');t.locator('#F').fill('2');assert '等待' in t.locator('#status').inner_text();t.locator('#solve').click();assert '脱离接触' in t.locator('#metrics').inner_text();t.locator('#F').fill('1');t.locator('#solve').click();assert '零法向中性极限' in t.locator('#metrics').inner_text();assert not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh world-frame force projection/inequality checks; residual',mx,'states',counts,'actual dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
