import json,subprocess,sys,random,math,os
from fractions import Fraction as F
from pathlib import Path
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]).resolve();rng=random.Random(467)
rows=[]
for i in range(150):
 rows.append([rng.randrange(0,501)/100,rng.randint(10,200),rng.choice([0,1,10,50,200,1000000,rng.randint(0,1000000)]),rng.choice([0,1,10,50,200,1000000,rng.randint(0,1000000)]),rng.choice(['finite','open']),rng.choice(['finite','open']),rng.randint(1,100),rng.randint(1,10)])
rows += [[3,50,0,0,'finite','finite',10,10],[3,50,0,100,'finite','open',10,10],[3,50,50,50,'finite','finite',10,10],[5,10,1000000,1000000,'open','open',100,10],[5,200,0,1000000,'finite','finite',100,10]]
js="const M=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(a.map(x=>M.solve(...x))))"
zs=json.loads(subprocess.run(['node','-e',js,str(r/'model.js')],input=json.dumps(rows),text=True,capture_output=True,check=True).stdout)
def same(a,b):assert math.isclose(a,float(b),rel_tol=1e-10,abs_tol=1e-10),(a,b)
for row,z in zip(rows,zs):
 vs,Z,rs,rl,src,load,delay,K=row;vs,Z,rs,rl=map(lambda x:F(str(x)),(vs,Z,rs,rl))
 gs=F(1) if src=='open' else (rs-Z)/(rs+Z);gl=F(1) if load=='open' else (rl-Z)/(rl+Z);a=F(0) if src=='open' else vs*Z/(rs+Z);q=gs*gl
 for val,expect in [(z['gs'],gs),(z['gl'],gl),(z['A0'],a),(z['q'],q)]:same(val,expect)
 # independent exact rational closed-form finite sums including q=±1.
 def geom(n):return F(n) if q==1 else (1-q**n)/(1-q)
 for j,R in enumerate(z['rows']):
  assert R['j']==j and R['t']==j*delay
  expectedL=(1+gl)*a*geom((j+1)//2);expectedS=a+(1+gs)*gl*a*geom(j//2)
  same(R['L'],expectedL);same(R['S'],expectedS)
  wave=a if j==0 else (a*q**((j-1)//2) if j%2 else gl*a*q**(j//2-1))
  same(R['wave'],wave);same(R['inc'],wave if j==0 else wave*(1+gl if j%2 else 1+gs))
 if not a:assert z['limit']==0
 elif abs(q)<1:
  steady=a*(1+gl)/(1-q);same(z['limit'],steady)
 else:assert z['limit'] is None
print('155 source/load/edge configurations, exact Fraction closed-form endpoint and increments PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda rr:rr.abort());q.goto((r/'index.html').as_uri())
  for args,src,load,mode in [([5,200,0,1000000,100,10],'finite','finite','衰减'),([5,10,1000000,1000000,100,10],'open','open','无激励'),([3,50,0,100,10,10],'finite','open','无衰减保证')]:
   for k,v in zip(['vs','z','rs','rl','delay','K'],args):q.fill('#'+k,str(v))
   q.select_option('#src',src);q.select_option('#load',load);assert not q.locator('#metrics').inner_text();q.click('#solve')
   assert mode in q.locator('#steady').inner_text() and q.locator('#rows tr').count()==21
   assert q.locator('svg text').evaluate_all('(els)=>els.every(e=>{let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.fill('#z','0');q.click('#solve');assert not q.locator('#metrics').inner_text();q.click('#match');assert '衰减' in q.locator('#steady').inner_text();q.click('#reset');assert not err;q.close();print(w,'extreme finite, open/open, undamped, stale, invalid, presets, SVG bbox PASS')
 b.close()
