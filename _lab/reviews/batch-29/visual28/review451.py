import math,random,json,subprocess,sys,os
import numpy as np
from pathlib import Path
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]).resolve();rng=random.Random(451)
rows=[]
for _ in range(100):
 lo,hi=sorted([rng.uniform(-12,12),rng.uniform(-12,12)]);ref=rng.uniform(lo,hi);beta=rng.uniform(.01,.95)
 rows.append([hi,lo,ref,beta,rng.uniform(0,12),rng.uniform(0,2),rng.choice(['high','low'])])
rows += [[12,-12,0,.95,12,2,i] for i in ['high','low']]+[[5,-5,0,.2,0,0,i] for i in ['high','low']]+[[5,-5,-5,.25,0,0,'low'],[5,-5,5,.25,0,0,'high']]
js="const M=require(process.argv[1]);let r=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(r.map(x=>{let z=M.cfg(...x);return {z,s:M.simulate(z)}})))"
zs=json.loads(subprocess.run(['node','-e',js,str(r/'model.js')],input=json.dumps(rows),text=True,capture_output=True,check=True).stdout)
for row,got in zip(rows,zs):
 hi,lo,ref,beta,amp,noise,initial=row;z=got['z'];s=got['s'];u=ref+beta*(hi-ref);l=ref+beta*(lo-ref)
 assert abs(u-z['upper'])<1e-12 and abs(l-z['lower'])<1e-12
 ts=np.arange(401)/200;v=ref+amp*(1-4*np.abs(ts%1-.5))+noise*np.sin(2*np.pi*17*ts)
 np.testing.assert_allclose([x['v'] for x in s['rows']],v,atol=1e-11,rtol=1e-11)
 # independent event-index oracle: last threshold hit overrides initial state; deadband leaves previous event
 states=[];fixed=[]
 for i in range(401):
  sample=np.array([x['v'] for x in s['rows'][:i+1]])
  # use exact threshold as serialized to preserve numeric equality
  hits=np.flatnonzero((sample>=z['upper'])|(sample<=z['lower']))
  state=('low' if sample[hits[-1]]>=z['upper'] else 'high') if len(hits) else initial
  states.append(state);fixed.append('low' if sample[-1]>=ref else 'high')
 assert states==[x['state'] for x in s['rows']] and fixed==[x['fixed'] for x in s['rows']]
 assert s['sw']==sum(a!=b for a,b in zip(states,states[1:])) and s['swFixed']==sum(a!=b for a,b in zip(fixed,fixed[1:]))
 assert [x['out'] for x in s['rows']]==[hi if x=='high' else lo for x in states]
print('106 configurations ×401 samples=42506 independent wave/event-index/count and output checks PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda rr:rr.abort());q.goto((r/'index.html').as_uri())
  for values,ini in [([12,-12,0,.95,12,2],'low'),([5,-5,0,.2,0,0],'low'),([5,-5,-5,.25,0,0],'low')]:
   for k,v in zip(['vh','vl','ref','beta','amp','noise'],values):q.fill('#'+k,str(v))
   q.select_option('#initial',ini);assert not q.locator('#metrics').inner_text();q.click('#solve');assert '采样序列计算完成' in q.locator('#status').inner_text()
   assert q.locator('svg text').evaluate_all('(els)=>els.every(e=>{let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.fill('#beta','0');q.click('#solve');assert not q.locator('#metrics').inner_text();q.click('#reset');assert '完成' in q.locator('#status').inner_text() and not err;q.close();print(w,'extreme, initial state/deadband, threshold equality, stale, invalid, reset, SVG bbox PASS')
 b.close()
