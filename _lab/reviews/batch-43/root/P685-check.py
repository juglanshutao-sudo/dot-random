from pathlib import Path
import os,sys,json,hashlib,random,subprocess,numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p685-space-saving'
def verify(seq,k,r):
 # Array-based exact counter-state model, MG cancels one group of k+1 distinct tokens.
 ss=np.zeros(32,dtype=int);e=np.zeros(32,dtype=int);mg=np.zeros(32,dtype=int);actual=np.bincount(seq,minlength=32).astype(int);D=0
 for x in seq:
  if ss[x]:ss[x]+=1
  elif np.count_nonzero(ss)<k:ss[x]=1
  else:
   ids=np.flatnonzero(ss);v=int(ids[np.argmin(ss[ids])]);ss[x]=ss[v]+1;e[x]=ss[v];ss[v]=e[v]=0
  if mg[x] or np.count_nonzero(mg)<k:mg[x]+=1
  else:mg=np.maximum(mg-1,0);D+=1
 absent=int(min(ss[ss>0])) if np.count_nonzero(ss)==k else 0
 assert sum(ss)==len(seq) and sum(mg)+(k+1)*D==len(seq)
 assert r['absentBound']==absent and r['decrements']==D and r['ssRetained']==np.count_nonzero(ss) and r['mgRetained']==np.count_nonzero(mg) and r['ssError']==int(sum((ss-actual)[ss>0])) and r['mgError']==int(sum(actual-mg))
 heavy=actual>len(seq)/k;assert r['heavy']==int(sum(heavy)) and r['ssHeavy']==r['mgHeavy']==r['heavy']
 for i,z in enumerate(r['rows']):
  assert (z['x'],z['truth'],z['ss'],z['error'],z['mg'])==(i,actual[i],int(ss[i]) if ss[i] else None,int(e[i]) if ss[i] else None,mg[i])
  if ss[i]:assert ss[i]-e[i]<=actual[i]<=ss[i]
  else:assert actual[i]<=absent
  assert mg[i]<=actual[i]<=mg[i]+D
data=json.loads((p/'evidence/experiment.json').read_text())
for r in data:verify(r['seq'],r['k'],r)
rng=random.Random(685);cases=[dict(s=[rng.randrange(32) for _ in range(rng.randrange(501))],k=rng.randrange(1,33)) for _ in range(100)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>M.solve(c.s,c.k))))"],cwd=p,input=json.dumps(cases),text=True))
for c,r in zip(cases,out):verify(c['s'],c['k'],r)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#k').fill('1');t.locator('#a').fill('31 31 0 0 0');assert not t.locator('#table tbody tr').count();t.locator('#go').click();rows=t.locator('#table tbody tr');assert '未留存 [0,5]' in rows.last.inner_text();t.locator('#a').fill('32');t.locator('#go').click();assert t.locator('#err').inner_text() and not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(out),'fresh array state / cancellation certificate, retained bounds and absent intervals, dual width PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
