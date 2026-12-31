from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p813-static-rmq-comparison-ledger'
rng=random.Random(813);cases=[]
for i in range(180):
 n=rng.randrange(1,129);a=[rng.randrange(-100,101) for _ in range(n)];qs=[sorted((rng.randrange(n),rng.randrange(n))) for _ in range(rng.randrange(1,121))];cases.append((a,qs))
cases.extend([([0]*128,[[0,127]]),([0]*128,[[1,126]]*120)])
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([a,q])=>{let s=M.sparse(a),t=M.segment(a);return {sb:s.build,sc:s.cells,tb:t.build,tc:t.cells,s:q.map(([l,r])=>M.sparseQuery(s,l,r)),t:q.map(([l,r])=>M.segQuery(t,l,r))}})))"],input=json.dumps(cases),text=True,cwd=p));nt=0;win=[0,0,0]
for (a,qs),z in zip(cases,out):
 n=len(a);blocks=[n-(1<<k)+1 for k in range(n.bit_length())];assert z['sb']==sum(blocks[1:]) and z['sc']==sum(blocks) and z['tb']==n-1 and z['tc']==2*n-1
 levels=[[(0,n-1)]]
 while any(l<r for l,r in levels[-1]):
  levels.append([(x,y) for l,r in levels[-1] if l<r for x,y in ((l,(l+r)//2),((l+r)//2+1,r))])
 allnodes=[q for level in levels for q in level];ss=z['sb'];tt=z['tb']
 for (l,r),s,t in zip(qs,z['s'],z['t']):
  expected=min(a[l:r+1]);L=r-l+1;w=1<<(L.bit_length()-1);cover=sorted([list(x) for x in allnodes if l<=x[0]<=x[1]<=r and not any(l<=y[0]<=x[0]<=x[1]<=y[1]<=r and y!=x for y in allnodes)])
  assert s['value']==t['value']==expected and s['cmp']==(0 if L==w else 1) and t['cmp']==len(cover)-1 and t['cover']==cover
  ss+=s['cmp'];tt+=t['cmp'];nt+=1
 win[(0 if ss<tt else 1 if tt<ss else 2)]+=1
assert win[0]>0 and win[1]>0
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#a').fill('5 -2 3 -5 8');t.locator('#q').fill('0-4 1-3 1-1 3-4');t.locator('#go').click()
  assert [int(x) for x in t.locator('#table tbody tr td:nth-child(2)').all_inner_texts()]==[-5,-5,-2,-5]
  t.locator('#q').fill('0-5');t.locator('#go').click();assert t.locator('#err').inner_text() and not t.locator('#table tbody tr').count()
  t.locator('#q').fill('3-3');t.locator('#go').click();assert t.locator('#table tbody tr').count()==1
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),nt,'fresh queries vs brute-force min and independently enumerated maximal interval cover; total comparison win sparse/segment/tie',win,'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
