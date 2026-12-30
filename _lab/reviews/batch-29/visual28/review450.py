import math,random,json,subprocess,sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]).resolve();rng=random.Random(450)
rows=[[rng.uniform(.01,10),rng.uniform(1,100),rng.uniform(100,2000),rng.uniform(0,180)] for _ in range(250)]
rows += [[x,y,z,t] for x in [.01,10] for y in [1,100] for z in [100,2000] for t in [0,89.999,90,90.001,180]]
js="const M=require(process.argv[1]);let r=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(r.map(x=>M.solve(...x))))"
zs=json.loads(subprocess.run(['node','-e',js,str(r/'model.js')],input=json.dumps(rows),text=True,capture_output=True,check=True).stdout)
for row,q in zip(rows,zs):
 rmm,smn,rho,t=row;rad=rmm*1e-3;s=smn*1e-3
 # Vertical force balance around wetting perimeter then hydrostatic equilibrium.
 vertical=2*math.pi*rad*s*(0 if t==90 else math.sin(math.radians(90-t)));area=math.pi*rad**2;height=vertical/(rho*9.81*area);pressure=-vertical/area
 for a,b in [(q['F'],vertical),(q['h'],height),(q['dp'],pressure),(q['Bo'],rho*9.81*rad**2/s),(q['cap'],math.sqrt(s/(rho*9.81)))]:assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(row,a,b)
 assert q['state']==('上升' if t<90 else '下降' if t>90 else '齐平')
 assert q['small']==(q['Bo']<=.1)
print('290 independent force/area hydrostatic checks, Bond and signed class PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda rr:rr.abort());q.goto((r/'index.html').as_uri())
  for args,state in [([.01,100,100,0],'上升'),([.01,100,100,180],'下降'),([10,1,2000,90],'齐平')]:
   for k,v in zip(['r','s','rho','theta'],args):q.fill('#'+k,str(v))
   assert q.locator('#metrics').inner_text()=='';q.click('#solve');assert state in q.locator('#valid').inner_text()
   assert q.locator('svg text').evaluate_all('(els)=>els.every(e=>{let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.fill('#r','0');q.click('#solve');assert not q.locator('#metrics').inner_text();q.click('#reset');assert '上升' in q.locator('#valid').inner_text() and not err;q.close();print(w,'extreme positive/negative/neutral, stale, invalid, reset, SVG bbox PASS')
 b.close()
