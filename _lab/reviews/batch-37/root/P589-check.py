from pathlib import Path
import sys,json,subprocess,random,heapq,os,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p589-weighted-cover'
def optimum(n,a):
 goal=(1<<n)-1;d={0:0};q=[(0,0)]
 while q:
  c,m=heapq.heappop(q)
  if m==goal:return c
  if c!=d[m]:continue
  for s in a:
   new=m|s['mask'];nc=c+s['cost']
   if nc<d.get(new,float('inf')):d[new]=nc;heapq.heappush(q,(nc,new))
def check(n,a,v):
 assert optimum(n,a)==v['optCost']
 if v['optCost'] is None:assert v['greedyCost'] is None;return
 for key,cost in [('greedy','greedyCost'),('opt','optCost')]:
  assert len(v[key])==len(set(v[key]))
  m=0;s=0
  for i in v[key]:m|=a[i]['mask'];s+=a[i]['cost']
  assert m==(1<<n)-1 and s==v[cost]
 assert v['greedyCost']>=v['optCost']
data=json.loads((p/'evidence/experiment.json').read_text())
for d in data:check(d['n'],d['a'],d.get('result',d.get('r',d)))
rng=random.Random(1729);cases=[dict(n=n,a=[dict(cost=rng.randrange(1,31),mask=rng.randrange(1,1<<n)) for _ in range(rng.randrange(1,11))]) for n in [2,3,5,7,10] for _ in range(24)]
script="const M=require('./model.js');let d=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(d.map(x=>M.solve(x.n,x.a))))"
out=json.loads(subprocess.check_output(['node','-e',script],cwd=p,input=json.dumps(cases),text=True))
for c,v in zip(cases,out):check(c['n'],c['a'],v)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);tab=c.new_page();err=[];tab.on('pageerror',lambda e:err.append(str(e)));tab.goto((p/'index.html').as_uri());tab.locator('#example').click();assert '12' in tab.locator('#result').inner_text() and '8' in tab.locator('#result').inner_text()
  tab.locator('#n').fill('3');assert '变更' in tab.locator('#result').inner_text();tab.locator('#a').fill('5: 0\n3: 1');tab.locator('#go').click();assert '不可行' in tab.locator('#result').inner_text();assert not err;assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  c.close()
 b.close()
print('72 recorded + 120 independently seeded; Dijkstra over coverage states, chosen witness cost/cover, 1440/320 offline counterexample and infeasible PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
