from pathlib import Path
from collections import Counter
import sys,json,subprocess,os,hashlib,random,numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p653-counting-bloom'
mask=(1<<32)-1
def h(x,j,m,s):
 z=((x+1)*0x9e3779b1&mask)^((j+1)*0x85ebca6b&mask)^s
 for c in (0x7feb352d,0x846ca68b):
  z=((z^(z>> (16 if c==0x7feb352d else 15)))*c)&mask
 return (z^(z>>16))%m
def record(ops,m,k,s,r):
 # Independent terminal multisets and ever-inserted indicator, not a streaming update algorithm.
 positive=Counter(x for x,d in ops if d==1);negative=Counter(x for x,d in ops if d==-1)
 final=np.array([positive[x]-negative[x] for x in range(32)])
 A=np.array([[sum(h(x,j,m,s)==b for j in range(k)) for x in range(32)] for b in range(m)])
 counts=A@final
 occupancy=(A@np.array([positive[x] for x in range(32)])>0).astype(int)
 assert np.array_equal(counts,r['b']) and np.array_equal(occupancy,r['o'])
 est=[min(counts[h(x,j,m,s)] for j in range(k)) for x in range(32)]
 old=[all(occupancy[h(x,j,m,s)] for j in range(k)) for x in range(32)]
 assert all(e>=v for e,v in zip(est,final))
 absent=[i for i,v in enumerate(final) if v==0]
 assert r['absent']==len(absent) and r['fp']==sum(est[i]>0 for i in absent) and r['old']==sum(old[i] for i in absent)
 if 'rows' in r:
  assert all((z['x'],z['truth'],z['count'],z['ordinary'])==(i,final[i],est[i],old[i]) for i,z in enumerate(r['rows']))
data=json.loads((p/'evidence/experiment.json').read_text())
for r in data:record(r['ops'],r['m'],r['k'],r['seed'],r)
rng=random.Random(653);cases=[]
for _ in range(100):
 ops=[];active=[]
 for i in range(rng.randrange(100)):
  if active and rng.random()<.48:
   x=active.pop(rng.randrange(len(active)));ops.append([x,-1])
  else:
   x=rng.randrange(32);active.append(x);ops.append([x,1])
 cases.append(dict(ops=ops,m=rng.randrange(2,129),k=rng.randrange(1,8),seed=rng.randrange(2**32)))
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>M.solve(c.ops,c.m,c.k,c.seed))))"],cwd=p,input=json.dumps(cases),text=True))
for c,r in zip(cases,out):record(c['ops'],c['m'],c['k'],c['seed'],r)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errors=[];t.on('pageerror',lambda e:errors.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#a').fill('31 1\n31 1\n31 -1\n31 -1');assert not t.locator('#table tbody tr').count();t.locator('#go').click();assert '计数误报 0' in t.locator('#result').inner_text();assert t.locator('#table tbody tr').last.locator('td').all_inner_texts()==['31','0','0','是'];t.locator('#a').fill('31 1\n31 -1\n31 -1');t.locator('#go').click();assert '非法删除' in t.locator('#err').inner_text() and not errors and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(out),'fresh valid multiset incidence-matrix certificates and real dual browser deletion/invalid/stale PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
