from pathlib import Path
from collections import deque
import os,sys,json,hashlib,random,subprocess
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p701-clock-page-replacement'
def verify(seq,k,penalty,r):
 # Indep rotating queue includes physical frame labels; timestamp LRU and insertion FIFO.
 ring=deque([(i,None,0) for i in range(k)]);last={};insert={};miss=[0,0,0];scan=0
 for t,v in enumerate(seq):
  hits=[False]*3;step=0
  for j,(i,page,b) in enumerate(ring):
   if page==v:ring[j]=(i,page,1);hits[0]=True;break
  if not hits[0]:
   miss[0]+=1
   while True:
    i,page,b=ring.popleft();step+=1
    if not b:ring.append((i,v,1));break
    ring.append((i,page,0))
  scan+=step
  if v in last:hits[1]=True
  else:
   miss[1]+=1
   if len(last)==k:del last[min(last,key=last.get)]
  last[v]=t
  if v in insert:hits[2]=True
  else:
   miss[2]+=1
   if len(insert)==k:del insert[min(insert,key=insert.get)]
   insert[v]=t
  if 'rows' in r:
   z=r['rows'][t];frames=[dict(v=x[1],b=x[2]) for x in sorted(ring)];assert z['v']==v and z['frames']==frames and z['hand']==ring[0][0] and z['lru']==sorted(last,key=last.get) and z['fifo']==sorted(insert,key=insert.get) and z['stepScan']==step and z['hits']==hits
 assert r['miss']==miss and r['scan']==scan and r['cost']==[m*penalty for m in miss]
data=json.loads((p/'evidence/experiment.json').read_text())
for r in data:verify(r['seq'],r['k'],100,r)
rng=random.Random(701);cases=[dict(s=[rng.randrange(32) for _ in range(rng.randrange(501))],k=rng.randrange(1,17),p=rng.randrange(1001)) for _ in range(100)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>M.solve(c.s,c.k,c.p))))"],cwd=p,input=json.dumps(cases),text=True))
for c,r in zip(cases,out):verify(c['s'],c['k'],c['p'],r)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#a').fill('31 31 31');assert not t.locator('#table tbody tr').count();t.locator('#go').click();assert '1 / 1 / 1' in t.locator('#result').inner_text() and 'CLOCK候选访问 1' in t.locator('#buckets').inner_text();t.locator('#a').fill('32');t.locator('#go').click();assert t.locator('#err').inner_text() and not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(out),'fresh exact rotating frame queue/timestamp LRU/insertion FIFO histories and candidate visits, dual width PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
