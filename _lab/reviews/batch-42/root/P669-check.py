from pathlib import Path
import os,sys,json,hashlib,subprocess,random,numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p669-conservative-count-min'
mask=2**32-1
def h(x,j,m,s):
 z=((x+1)*0x9e3779b1&mask)^((j+1)*0x85ebca6b&mask)^s
 z=((z^(z>>16))*0x7feb352d)&mask;z=((z^(z>>15))*0x846ca68b)&mask
 return (z^(z>>16))%m
def record(ops,w,d,s,r):
 # Independent conservative update via single-unit minima, aggregate standard by final multiplicity.
 positions=[[h(x,j,w,s) for j in range(d)] for x in range(32)]
 C=[[0]*w for j in range(d)];f=np.zeros(32,dtype=int);writes=0
 for x,n in ops:
  f[x]+=n;old=[C[j][i] for j,i in enumerate(positions[x])]
  for _ in range(n):
   mi=min(C[j][i] for j,i in enumerate(positions[x]))
   for j,i in enumerate(positions[x]):
    if C[j][i]==mi:C[j][i]+=1
  writes+=sum(C[j][i]!=old[j] for j,i in enumerate(positions[x]))
 A=np.zeros((d,w),dtype=int)
 for x,count in enumerate(f):
  for j,i in enumerate(positions[x]):A[j,i]+=count
 std=[min(A[j,i] for j,i in enumerate(pos)) for pos in positions];con=[min(C[j][i] for j,i in enumerate(pos)) for pos in positions]
 assert np.all(f<=con) and np.all(np.array(con)<=std) and np.all(np.array(C)<=A)
 assert r['writes']==writes and r['standardWrites']==len(ops)*d
 assert r['standardMAE']==float(np.mean(std-f)) and r['conservativeMAE']==float(np.mean(con-f))
 if 'rows' in r:
  assert np.array_equal(r['a'],A) and r['c']==C
  assert all((z['x'],z['truth'],z['standard'],z['conservative'])==(i,f[i],std[i],con[i]) for i,z in enumerate(r['rows']))
data=json.loads((p/'evidence/experiment.json').read_text())
for r in data:record(r['ops'],r['w'],r['d'],r['seed'],r)
rng=random.Random(669);cases=[dict(ops=[[rng.randrange(32),rng.randrange(1,101)] for _ in range(rng.randrange(0,81))],w=rng.randrange(2,129),d=rng.randrange(1,8),s=rng.randrange(2**32)) for _ in range(100)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>M.solve(c.ops,c.w,c.d,c.s))))"],cwd=p,input=json.dumps(cases),text=True))
for c,r in zip(cases,out):record(c['ops'],c['w'],c['d'],c['s'],r)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#a').fill('31 100\n31 100\n31 1');assert not t.locator('#table tbody tr').count();t.locator('#go').click();assert t.locator('#table tbody tr').last.locator('td').all_inner_texts()==['31','201','201','201'];t.locator('#a').fill('31 101');t.locator('#go').click();assert '增量' in t.locator('#err').inner_text() and not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(cases),'fresh unit-increment oracle, all hash buckets/counters/MAEs bounded/dual width PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
