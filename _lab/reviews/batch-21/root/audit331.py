from pathlib import Path
import subprocess,json,hashlib,os
from playwright.sync_api import sync_playwright
p=next(Path(__file__).resolve().parents[4].glob('p331-*'))
rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==288
# Obtain actual JS model output independently from the stored summary.
r=subprocess.run(['node','-e',"const M=require('./model.js'), fs=require('fs'); const d=JSON.parse(fs.readFileSync('evidence/experiment.json')); process.stdout.write(JSON.stringify(d.map(x=>M.run(x.shards))))"],cwd=p,check=True,capture_output=True)
actual=json.loads(r.stdout);assert len(actual)==len(rows)
win=[0,0,0];n=0
for row,a in zip(rows,actual):
 lists=[[(t,i,j) for j,t in enumerate(s)] for i,s in enumerate(row['shards'])]
 truth=sorted(z for l in lists for z in l);n+=len(truth)
 assert [tuple(x) for x in a['heap']['out']]==truth==[tuple(x) for x in a['pair']['out']]
 for name in ['heap','pair']:assert all(a[name][k]==v for k,v in row[name].items())
 # independently account for every pairwise comparison by advancing indices
 comparisons=writes=passes=0
 while len(lists)>1:
  merged=[]
  for i in range(0,len(lists),2):
   if i==len(lists)-1:merged.append(lists[i]);continue
   x,y=lists[i:i+2];j=k=0
   while j<len(x) and k<len(y):
    comparisons+=1
    if x[j]<=y[k]:j+=1
    else:k+=1
   z=sorted(x+y);merged.append(z);writes+=len(z)
  lists=merged;passes+=1
 assert [comparisons,writes,passes]==[a['pair'][x] for x in ['comparisons','writes','passes']]
 h=[];hc=0;maxh=0;out=[]
 # Explicit equivalent binary heap variant, count key comparisons.
 def le(x,y):
  global hc;hc+=1;return x<=y
 def lt(x,y):
  global hc;hc+=1;return x<y
 def push(z):
  global maxh
  h.append(z);maxh=max(maxh,len(h));i=len(h)-1
  while i:
   j=(i-1)//2
   if le(h[j],h[i]):break
   h[j],h[i]=h[i],h[j];i=j
 for i,s in enumerate(row['shards']):
  if s:push((s[0],i,0))
 while h:
  z=h[0];last=h.pop()
  if h:
   h[0]=last;i=0
   while 2*i+1<len(h):
    k=2*i+1
    if k+1<len(h) and lt(h[k+1],h[k]):k+=1
    if le(h[i],h[k]):break
    h[i],h[k]=h[k],h[i];i=k
  out.append(z);_,i,j=z
  if j+1<len(row['shards'][i]):push((row['shards'][i][j+1],i,j+1))
 assert out==truth and hc==a['heap']['comparisons'] and maxh==a['heap']['maxActive']
 win[0 if hc<comparisons else 1 if hc>comparisons else 2]+=1
print('288 cases,',n,'ordered tuples; both output and independently recomputed exact counters; heap/pair/tie',win)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  q=b.new_page(offline=True,accept_downloads=True,viewport={'width':width,'height':820});err=[];remote=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri());q.locator('#kind').select_option('ties');q.locator('#k').fill('5');q.locator('#n').fill('64');q.locator('#seed').fill('0');assert q.locator('#result').is_hidden();q.locator('#run').click()
  with q.expect_download() as dl:q.locator('#download').click()
  r=json.loads(dl.value.path().read_text());assert r['heap']['out']==r['pair']['out']==sorted(r['heap']['out']) and len(r['heap']['out'])==320
  q.locator('#seed').fill('');q.locator('#run').click();assert q.locator('#download').is_disabled() and q.locator('#result').is_hidden();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not remote;q.close();print(width,'offline ties/stable seed=0/download/stale PASS')
 b.close()
print('SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
