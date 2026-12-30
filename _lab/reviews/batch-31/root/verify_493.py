from pathlib import Path
import os,sys,json,gzip,hashlib,subprocess,math
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4];p=next(r.glob('p493-*'));raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0];data=json.loads(raw)
def ref(a):
 return [{'key':a[i],'id':i} for i in sorted(range(len(a)),key=lambda j:(a[j],j))]
def counters(a):
 # Determine merge comparison count without simulating a merge: sorted merged ID order
 # tells the first half to exhaust. Last member's position equals comparisons.
 n=len(a);w=1;cmp=0;passes=0
 while w<n:
  for start in range(0,n,2*w):
   mid=min(start+w,n);end=min(start+2*w,n)
   if mid==end:continue
   ids=sorted(range(start,end),key=lambda j:(a[j],j))
   lastL=max(j for j,i in enumerate(ids) if i<mid);lastR=max(j for j,i in enumerate(ids) if i>=mid)
   cmp+=min(lastL,lastR)+1
  w*=2;passes+=1
 return cmp,n*passes+cmp,n*passes
for a in data:
 x=a['a'];n=len(x);z=ref(x)
 for mode in ['radix','merge']:assert a[mode]['records']==z
 R,M=a['radix'],a['merge'];assert (R['reads'],R['writes'],R['bucketIterations'],R['countIncrements'],R['scatterIncrements'],R['comparisons'])==(8*n,4*n,1024,4*n,4*n,0)
 assert (M['comparisons'],M['reads'],M['writes'])==counters(x),(a['mode'],n)
extra=[[],[0],[-2147483648,2147483647,-1,0,0,-2147483648], [3,-2,3,-2,1],list(range(30,0,-1))]
res=json.loads(subprocess.check_output(['node','-e','const M=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(a=>M.run(a))))',json.dumps(extra)],cwd=p,text=True))
for a,z in zip(extra,res):
 assert z['ref']==ref(a) and z['merge']['records']==ref(a)
 for k,step in enumerate(z['radix']['trace'],1):
  modulus=256**k;exp=sorted(range(len(a)),key=lambda i:((a[i]+2**31)%modulus,i))
  assert [x['id'] for x in step['records']]==exp
 assert (z['merge']['comparisons'],z['merge']['reads'],z['merge']['writes'])==counters(a)
print('P493 exact archive SHA; independently sorted records and merge comparison count by exhaustion position:',len(data),'archive and',len(extra),'extra, radix prefix ordering all stages')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':900},offline=True);q=c.new_page();errors=[];remote=[];q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri())
  a=[-2147483648,1,-1,1,2147483647,-1];q.locator('#keys').fill(','.join(map(str,a)));assert '输入已变更' in q.locator('#result').inner_text();q.locator('#go').click()
  expected=[f"{x['key']}#{x['id']}" for x in ref(a)]
  for mode in ['radix','merge']:
   q.locator('#which').select_option(mode);assert q.locator('#items .chip').all_inner_texts()==expected
  q.locator('#keys').fill('-2147483649');q.locator('#go').click();assert '32位整数' in q.locator('#err').inner_text()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not errors and not remote;print(width,'actual stable ties/signed extreme, invalid, offline PASS');c.close()
 b.close()
print('P493 PASS SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
