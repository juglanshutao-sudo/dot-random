from pathlib import Path
import os,sys,json,hashlib,random,subprocess,bisect
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p749-skiplist-probe-lab'
rng=random.Random(749)
cases=[dict(keys=[rng.randint(-240,240) for _ in range(rng.randint(0,128))],seed=rng.randint(0,2**32-1),prob=rng.choice([.25,.5,.75]),queries=[rng.randint(-260,260) for _ in range(70)]) for i in range(200)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(({keys,seed,prob,queries})=>{let s=M.build(keys,seed,prob);return {s,q:queries.map(k=>[M.search(s,k),M.binary(s.sorted,k)])}})))"],cwd=p,input=json.dumps(cases),text=True))
mx=0;total=0
def heights(keys,seed,prob):
 out={}
 for k in dict.fromkeys(keys):
  h=1
  while h<10:
   seed=(seed*1664525+1013904223)%(2**32)
   if seed>=prob*2**32:break
   h+=1
  out[k]=h
 return out
def traverse(levels,k):
 cur=-float('inf');cnt=steps=drops=0
 for i,lev in reversed(list(enumerate(levels))):
  for v in lev[bisect.bisect_right(lev,cur):]:
   cnt+=1
   if v==k:return dict(found=True,cmp=cnt,hops=steps,drops=drops)
   if v>k:break
   cur=v;steps+=1
  if i:drops+=1
 return dict(found=False,cmp=cnt,hops=steps,drops=drops)
for a,o in zip(cases,out):
 h=heights(a['keys'],a['seed'],a['prob']);s=o['s'];assert s['sorted']==sorted(h);assert {n['k']:n['h'] for n in s['nodes']}==h;H=max([1,*h.values()]);assert s['height']==H
 levs=[sorted(k for k in h if h[k]>i) for i in range(H)]
 for l,lev in enumerate(levs):
  j=s['head'][l];seq=[]
  while j>=0:
   assert len(seq)<len(h);seq.append(s['nodes'][j]['k']);j=s['nodes'][j]['next'][l]
  assert seq==lev
 for k,(r,b) in zip(a['queries'],o['q']):
  expected=traverse(levs,k);assert r==expected and b['found']==(k in h) and r['found']==(k in h);total+=1;mx=max(mx,r['cmp'])
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errors=[];remote=[];t.on('pageerror',lambda e:errors.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#a').fill('1 3 8 3 -5');t.locator('#q').fill('3 4 -5');t.locator('#seed').fill('0');t.locator('#p').select_option('0.75');assert not t.locator('#table tr').count();t.locator('#go').click();assert t.locator('#table tr').count()>=3
  t.locator('#seed').fill('-1');t.locator('#go').click();assert not t.locator('#table tr').count() and t.locator('#err').inner_text()
  assert not errors and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'seeded structures,',total,'fresh exact traversal/membership queries; max observed comparisons',mx,'real dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
