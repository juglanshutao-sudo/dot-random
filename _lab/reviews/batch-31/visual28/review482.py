import math,random,json,subprocess,sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]).resolve();rng=random.Random(482)
rows=[]
for k in range(300):
 n2,n1=sorted([rng.uniform(1,3),rng.uniform(1,3)]);rows.append([n1,n2,rng.uniform(1,3),rng.uniform(0,89.9)])
for n1,n2,n0 in [(1.5,1.46,1),(1.1,1,3),(3,1,1),(2,1.999999,2.8),(1.01,1,1.01)]:
 NA=math.sqrt((n1-n2)*(n1+n2))
 if NA/n0<1:
  alpha=math.degrees(math.asin(NA/n0))
  for off in [-1e-7,0,1e-7]:rows.append([n1,n2,n0,alpha+off])
 if n1/n0<1:
  alpha=math.degrees(math.asin(n1/n0))
  for off in [-1e-7,0,1e-7]:rows.append([n1,n2,n0,alpha+off])
js="const M=require(process.argv[1]);let r=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(r.map(x=>M.solve(...x))))"
zs=json.loads(subprocess.run(['node','-e',js,str(r/'model.js')],input=json.dumps(rows),text=True,capture_output=True,check=True).stdout)
for row,z in zip(rows,zs):
 n1,n2,n0,al=row;p=n0*math.sin(math.radians(al));NA=math.sqrt((n1-n2)*(n1+n2));acc=math.degrees(math.atan2(min(NA,n0),math.sqrt(max(0,n0*n0-min(NA,n0)**2))))
 assert abs(acc-z['accept'])<1e-8
 # longitudinal wavevector component in core is tangent to side wall, compare it to cladding wavenumber.
 if p>n1+1e-12:kind='端面全反射';assert z['phi'] is None
 elif abs(p-n1)<=1e-12:kind='端面临界（掠射）'
 else:
  long=math.sqrt((n1-p)*(n1+p));phi=math.degrees(math.atan2(p,long));assert abs(phi-z['phi'])<1e-8
  if abs(NA-p)<=1e-12:kind='侧壁临界'
  else:kind='几何可导引' if long>n2 else '侧壁不满足全反射'
 assert kind==z['kind'],(row,kind,z['kind'])
print(len(rows),'independent tangential wavevector entrance/sidewall classification+acceptance angle PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda rr:rr.abort());q.goto((r/'index.html').as_uri())
  for args,kind in [([1.1,1,3,89.9],'端面全反射'),([3,1,1,89.9],'几何可导引'),([1.5,1.499999,1,45],'侧壁不满足全反射')]:
   for k,v in zip(['n1','n2','n0','alpha'],args):q.fill('#'+k,str(v))
   assert not q.locator('#metrics').inner_text();q.click('#solve');assert kind in q.locator('#details').inner_text()
   assert q.locator('svg text').evaluate_all('(els)=>els.every(e=>{let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})') and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.click('#reset');q.click('#edge');assert '侧壁临界' in q.locator('#details').inner_text();q.fill('#n1','1');q.click('#solve');assert not q.locator('#metrics').inner_text();q.click('#reset');assert q.locator('#rows tr').count()==4 and not err;q.close();print(w,'entrance TIR, full cone, narrow cone, wall threshold, invalid/stale/reset, svg bbox PASS')
 b.close()
