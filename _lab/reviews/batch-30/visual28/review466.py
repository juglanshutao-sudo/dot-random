import sys,json,subprocess,random,math,os,cmath
from pathlib import Path
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]).resolve();rng=random.Random(466)
rows=[]
for _ in range(120):
 a=rng.uniform(.5,50);d=rng.uniform(max(a+1e-6,1),100);rows.append([rng.uniform(400,700),a,d,rng.uniform(1,45)])
rows += [[500,2,6,30],[500,2,6.3,30],[400,.5,100,45],[700,.5,1,1],[500,49.9,50,45],[500,1,3,30],[500,1,3.0000000001,30]]
js="const M=require(process.argv[1]);let r=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(r.map(x=>{let z=M.solve(...x);return {z,pts:Array.from({length:41},(_,i)=>{let u=z.u*(i/20-1);return [u,M.point(z.lam,z.a,z.d,u)]})}})))"
zs=json.loads(subprocess.run(['node','-e',js,str(r/'model.js')],input=json.dumps(rows),text=True,capture_output=True,check=True).stdout)
def amplitude(lam,a,d,u):
 # independent aperture complex exponential integral normalized by slit width; two centers ±d/2.
 k=2*math.pi*u/lam
 sl=1 if abs(k)<1e-14 else (cmath.exp(1j*k*a/2)-cmath.exp(-1j*k*a/2))/(1j*k*a)
 af=(cmath.exp(1j*k*d/2)+cmath.exp(-1j*k*d/2))/2
 return abs(sl)**2,abs(sl*af)**2
n=0
for row,data in zip(rows,zs):
 nm,a,d,theta=row;z=data['z'];lam=nm*.001;u=math.sin(math.radians(theta))
 expected=[m for m in range(200) if m*lam/d <=u+1e-12]
 assert expected==[x['m'] for x in z['orders']]
 for x in z['orders']:
  q=x['m']*a/d;miss=x['m']!=0 and round(q)!=0 and abs(q-round(q))<=1e-10
  assert x['missing']==miss and abs(x['theta']-math.degrees(math.asin(x['m']*lam/d)))<1e-10
  assert math.isclose(x['intensity'],amplitude(lam,a,d,x['u'])[1],rel_tol=1e-10,abs_tol=1e-11);n+=1
 for v,p in data['pts']:
  A,B=amplitude(lam,a,d,v);assert abs(A-p['e'])<1e-11 and abs(B-p['i'])<1e-11
 null=math.degrees(math.asin(lam/a)) if lam<=a else None
 assert (null is None and z['firstNull'] is None) or abs(null-z['firstNull'])<1e-10
print('127 configurations,',n,'nominal orders,',127*41,'sampled complex aperture intensity checks PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda rr:rr.abort());q.goto((r/'index.html').as_uri())
  for args in [[400,.5,100,45],[700,.5,1,1],[500,49.9,50,45]]:
   for k,v in zip(['lam','a','d','max'],args):q.fill('#'+k,str(v))
   assert not q.locator('#metrics').inner_text();q.click('#solve');assert q.locator('#rows tr').count()>0
   assert q.locator('svg text').evaluate_all('(els)=>els.every(e=>{let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.fill('#d','1');q.click('#solve');assert not q.locator('#metrics').inner_text();q.click('#missing');assert '缺级' in q.locator('#rows').inner_text();q.click('#noninteger');assert q.locator('#rows tr').count() and not err;q.close();print(w,'extreme resolution, small observation, stale, invalid, presets, SVG bbox PASS')
 b.close()
