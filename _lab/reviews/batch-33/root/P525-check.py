from pathlib import Path
import json,hashlib,os,sys,functools,math
import numpy as np
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]);sha=hashlib.sha256((r/'index.html').read_bytes()).hexdigest()
@functools.cache
def depths(n):
 if not n:return [()]
 return [tuple(v+1 for v in L)+(1,)+tuple(v+1 for v in R) for k in range(n) for L in depths(k) for R in depths(n-k-1)]
@functools.cache
def mat(n):return np.array(depths(n),dtype=np.int64)
def oracle(w):return int(np.min(mat(len(w))@np.array(w,dtype=np.int64)))
def trace(t,key):
 p=[]
 while t:
  k=t['key'];p.append(k)
  if k==key:return p
  t=t['left'] if key<k else t['right']
 raise AssertionError('missing key')
data=json.loads((r/'evidence/experiment.json').read_text())
for x in data:
 w=x['w'];assert oracle(w)==x['optimal']['cost']==x['oracle'];assert len(depths(len(w)))==x['enumerated']
 for name in ['optimal','median']:
  z=x[name];p=[trace(z['tree'],k) for k in range(1,len(w)+1)];assert all(a==b['path'] for a,b in zip(p,z['paths']));assert sum(a*len(b) for a,b in zip(w,p))==z['cost']
 assert x['median']['cost']>=x['optimal']['cost']
print('SHA',sha,len(data),'independent Catalan depth vectors, path reconstructions PASS; median worse',sum(x['median']['cost']>x['oracle'] for x in data))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in [1440,320]:
  q=b.new_page(viewport={'width':width,'height':850},offline=True);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.goto((r/'index.html').as_uri())
  for w in [[8,2,1,3,11],[0,0,2,0,1],[1,3,7,0,2,11,4,1,5,6]]:
   q.locator('#w').fill(','.join(map(str,w)));assert '输入已变更' in q.locator('#result').inner_text();q.locator('#go').click()
   assert 'DP最优 '+str(oracle(w))+' ·' in q.locator('#result').inner_text();assert q.locator('#table tbody tr').count()==len(w);assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.close();print(width,'actual independent optimal result/path table and stale state PASS')
 b.close()
