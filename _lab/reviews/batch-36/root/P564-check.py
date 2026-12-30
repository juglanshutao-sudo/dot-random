from pathlib import Path
import os,sys,json,hashlib,math,random,subprocess
from scipy.integrate import quad
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p564-beam-unit-load-energy'
rng=random.Random(564);qs=[['cant',2,200,2,.7],['ss',2,200,2,.5],['ss',3,1,-5,0],['cant',.5,1,5,1]]+[[mode,rng.uniform(.5,3),rng.uniform(1,1000),rng.uniform(-5,5),rng.random()] for mode in ['cant','ss'] for _ in range(100)]
out=json.loads(subprocess.check_output(['node','-e','const v=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(a=>v.calc(...a))))',json.dumps(qs)],cwd=p))
for (mode,L,EI,P,q),r in zip(qs,out):
 a=q*L
 # downward positive deflection, integrate curvature twice using geometric boundary conditions.
 M=lambda x:-P*(L-x) if mode=='cant' else P*min(x,L-x)/2
 f=lambda x:quad(lambda t:(x-t)*M(t)/EI,0,x,points=[L/2] if x>L/2 else None,epsabs=1e-12)[0]
 y=-f(a) if mode=='cant' else a/L*f(L)-f(a)
 U=quad(lambda x:M(x)**2/(2*EI),0,L,points=[L/2],epsabs=1e-12)[0]
 assert abs(y-r['d'])<1e-10 and abs(y-r['closed'])<1e-10 and abs(U-r['u'])<1e-10,(mode,L,EI,P,q,y,r)
print('204 independent curvature double integrals and energy quadratures PASS')
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri());pg.locator('#mode').select_option('ss');pg.locator('#L').fill('2');pg.locator('#EI').fill('200');pg.locator('#P').fill('2');pg.locator('#q').fill('0.5')
  assert pg.locator('#metrics').inner_html()=='';pg.locator('#solve').click();v=list(map(float,pg.locator('#metrics b').all_text_contents()));assert abs(v[0]-2*2**3/(48*200))<1e-8 and abs(v[0]-v[1])<1e-9 and abs(v[2]-4*8/(96*200))<1e-8
  pg.locator('#q').fill('0');pg.locator('#solve').click();assert float(pg.locator('#metrics b').first.inner_text())==0
  pg.locator('#EI').fill('0');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not e;pg.close()
 b.close()
print('PASS native midpoint/support/invalid/stale, dual width SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
