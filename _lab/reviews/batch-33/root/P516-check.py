from pathlib import Path
import json,hashlib,os,sys,math,cmath,random,subprocess
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]);sha=hashlib.sha256((r/'index.html').read_bytes()).hexdigest();ran=random.Random(516)
def calc(R1,C1,R2,C2,ratio):
 R1,R2=R1*1000,R2*1000;C1,C2=C1*1e-9,C2*1e-9
 f0=1/(2*math.pi*math.sqrt(R1*R2*C1*C2));w=2*math.pi*f0*ratio
 s=R1+1/(1j*w*C1);p=1/(1/R2+1j*w*C2);H=p/(s+p)
 return f0,H
args=[[10**ran.uniform(-1,2),10**ran.uniform(0,3),10**ran.uniform(-1,2),10**ran.uniform(0,3),10**ran.uniform(-2,2)] for _ in range(300)]+[[10,10,10,10,1],[.1,1000,100,1,.01],[100,1,.1,1000,100]]
code="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>m.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',code,str(r/'model.js')],input=json.dumps(args),text=True))
for a,o in zip(args,out):
 f0,h=calc(*a);assert abs(o['f0']/f0-1)<1e-12;assert abs(complex(o['real'],o['imag'])-h)<1e-12
 _,pk=calc(*a[:4],1);assert abs(abs(pk)-o['max'])<1e-12
 for k in ['lo','hi']:
  _,v=calc(*a[:4],o[k]);assert abs(abs(v)/abs(pk)-1/math.sqrt(2))<1e-10
print('SHA',sha,len(args),'independent impedance and both half-power checks PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':850},offline=True);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.goto((r/'index.html').as_uri())
  for a in [[9,15,25,48,.32],[50,30,5,3,1.7]]:
   for k,n in zip(['R1','C1','R2','C2','r'],a):q.locator('#'+k).fill(str(n))
   assert q.locator('#metrics b').count()==0;q.locator('#solve').click();v=q.locator('#metrics b');f0,h=calc(*a)
   for i,x in [(0,f0),(2,abs(h)),(3,math.degrees(cmath.phase(h)))]:assert math.isclose(float(v.nth(i).inner_text()),x,rel_tol=1e-5,abs_tol=1e-6)
   assert q.locator('#chart polyline').count()==2 and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.close();print(w,'real offline unequal-RC response, phase and stale state PASS')
 b.close()
