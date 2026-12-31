from pathlib import Path
import os,sys,json,hashlib,random,subprocess,math
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p717-array-growth-ledger'
def verify(ops,k):
 # Capacity is solely a function of maximum live size in this no-shrink model;
 # independent construct capacity threshold list, then use prefix max and threshold crossings.
 n=0;peak=0;cs=[0]
 while cs[-1]<sum(x==1 for x in ops):
  a=cs[-1];cs.append(a+4 if k=='chunk' else max(a+1,math.ceil(a*float(k))))
 rows=[];hi=0;total=0;peak=0;events=0;i=0
 for x in ops:
  n+=x;hi=max(hi,n);before=i
  while cs[i]<hi:i+=1
  moved=cs[before] if i!=before else 0;events+=i!=before;total+=moved;peak=max(peak,cs[i]-n)
  rows.append(dict(size=n,capacity=cs[i],moved=moved,total=total,slack=cs[i]-n))
 return dict(rows=rows,size=n,capacity=cs[i],total=total,peak=peak,events=events)
arch=[[1]*64,[1]*128,[1]*256,[1]*128+[-1]*96+[1]*64,[1,-1]*100]
for ops,line in zip(arch,(p/'evidence/experiment.log').read_text().splitlines()):
 data=json.loads(line[line.index('['):])
 for a in data:
  q=verify(ops,a['p']);assert all(a[k]==q[k] for k in ['total','capacity','size','peak','events'])
rng=random.Random(717);cases=[]
for _ in range(100):
 o=[];n=0
 for __ in range(rng.randrange(1,401)):
  x=-1 if n and rng.random()<.46 else 1;n+=x;o.append(x)
 for k in ['2','1.5','chunk']:cases.append(dict(ops=o,k=k))
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>M.simulate(c.ops,c.k))))"],cwd=p,input=json.dumps(cases),text=True))
for a,r in zip(cases,out):assert r==verify(a['ops'],a['k'])
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();e=[];t.on('pageerror',lambda e0:e.append(str(e0)));t.goto((p/'index.html').as_uri());t.locator('#a').fill('+16 -8 +8');assert not t.locator('#table tbody tr').count();t.locator('#go').click();v=[verify([1]*16+[-1]*8+[1]*8,k)['total'] for k in ['2','1.5','chunk']];assert ' / '.join(map(str,v)) in t.locator('#result').inner_text();t.locator('#a').fill('-1');t.locator('#go').click();assert t.locator('#err').inner_text() and not e and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print('15 archive summaries +',len(cases),'fresh threshold prefix-max independent ledgers, actual dual width PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
