from pathlib import Path
import os,sys,json,hashlib,math,random,subprocess
from scipy.integrate import quad
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p548-section-shear-profiles'
rng=random.Random(548);qs=[[2,1,3,.4],[1,.1,0,0],[10,3,-10,-1]]+[[rng.uniform(.1,10),rng.uniform(.1,3),rng.uniform(-10,10),rng.uniform(-1,1)] for _ in range(100)]
out=json.loads(subprocess.check_output(['node','-e','const x=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(a=>x.calc(...a))))',json.dumps(qs)],cwd=p))
for (A,c,V,q),r in zip(qs,out):
 R=math.sqrt(A/math.pi)
 for name,half,width in [('rect',c,lambda y:A/(2*c)),('circ',R,lambda y:2*math.sqrt(max(0,R*R-y*y)))]:
  I=quad(lambda y:width(y)*y*y,-half,half,epsabs=1e-9)[0];Q=quad(lambda y:y*width(y),q*half,half,epsabs=1e-9)[0];b=width(q*half)
  t=V*Q/(I*b) if b>1e-14 else 0
  val=r[name];assert abs(I-val['I'])<1e-7 and abs(Q-val['Q'])<1e-7 and abs(t-val['tau'])<1e-7,(r,name,I,Q,t)
print('206 independent cross-section quadratures PASS')
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri())
  pg.locator('#A').fill('2');pg.locator('#V').fill('-4');pg.locator('#q').fill('0');assert pg.locator('#rows').inner_html()=='';pg.locator('#solve').click();v=list(map(float,pg.locator('#metrics b').all_text_contents()));assert abs(v[0]+3)<1e-6 and abs(v[1]+8/3)<1e-4
  pg.locator('#q').fill('1');pg.locator('#solve').click();v=list(map(float,pg.locator('#metrics b').all_text_contents()));assert abs(v[0])+abs(v[1])<1e-10
  pg.locator('#A').fill('0');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not e;pg.close()
 b.close()
print('PASS actual sign/edge/invalid/stale, dual width SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
