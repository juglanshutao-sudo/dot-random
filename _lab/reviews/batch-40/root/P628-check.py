from pathlib import Path
import sys,json,subprocess,random,os,hashlib,numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p628-beam-shear-deflection'
rng=random.Random(628);cases=[[mode,rng.uniform(2,30),rng.uniform(0,.49),rng.uniform(-.001,.001),rng.random()] for mode in ['cant','ss'] for _ in range(100)]+[[mode,L,nu,0,x] for mode in ['cant','ss'] for L in [2,30] for nu in [0,.49] for x in [0,.5,1]]
out=json.loads(subprocess.check_output(['node','-e',"const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>{let a=m.calc(...c.slice(0,4));return {b:a.b,sh:a.sh,at:a.at(c[4]),ratio:a.ratio}})))"],cwd=p,input=json.dumps(cases),text=True))
# Independently apply unit virtual load at arbitrary x, integrate moment and shear products segmentwise.
nodes,weights=np.polynomial.legendre.leggauss(4);mx=0
def moment_shear(mode,L,at,s,P):
 if mode=='cant':return (P*(at-s),P) if s<at else (0.,0.)
 R=P*(L-at)/L;return (R*s,R) if s<at else (R*s-P*(s-at),R-P)
for (mode,L,nu,P,x),r in zip(cases,out):
 A=L if mode=='cant' else L/2;B=x*L;G=1/(2*(1+nu));ei=1/12;kg=5/6*G;bd=sd=0
 for a,b in zip(sorted(set([0,A,B,L]))[:-1],sorted(set([0,A,B,L]))[1:]):
  for t,w in zip(nodes,weights):
   q=(a+b)/2+(b-a)*t/2;M,V=moment_shear(mode,L,A,q,P);m,v=moment_shear(mode,L,B,q,1);bd+=M*m/ei*w*(b-a)/2;sd+=V*v/kg*w*(b-a)/2
 delta=max(abs(bd-r['at']['b']),abs(sd-r['at']['s']));mx=max(mx,delta);assert delta<1e-9,(mode,L,x,delta)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#mode').select_option('ss');t.locator('#p').fill('0');assert '等待' in t.locator('#status').inner_text();t.locator('#solve').click();assert all(float(x)==0 for x in t.locator('#metrics b').all_inner_texts()[:3]);t.locator('#s').fill('1');t.locator('#solve').click();assert '超范围' in t.locator('#status').inner_text();assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh arbitrary point virtual load quadrature, max absolute deflection component difference',mx,'dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
