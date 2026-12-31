from pathlib import Path
import os,sys,json,random,hashlib,subprocess,statistics
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p733-robin-hood-hashing'
rng=random.Random(733)
cases=[]
for _ in range(240):
 m=rng.randint(4,64); keys=[rng.randint(-3*m,3*m) for _ in range(rng.randint(0,128))]
 cases.append(dict(m=m,keys=keys,queries=list(range(-3*m,3*m+1))))
out=json.loads(subprocess.check_output(['node','-e',"let M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(({m,keys,queries})=>[false,true].map(r=>{let v=M.build(keys,m,r);return {t:v.t,rows:v.rows,count:v.count,q:queries.map(k=>M.search(v.t,k,r))}}))))"],cwd=p,input=json.dumps(cases),text=True))
nq=0;early=0;worst=[0,0]
for a,o in zip(cases,out):
 m=a['m'];expected=list(dict.fromkeys(a['keys']))[:m];expected=set(expected)
 for mode,v in enumerate(o):
  t=v['t'];actual={x['key'] for x in t if x is not None};assert actual==expected and v['count']==len(expected)
  for i,x in enumerate(t):
   if x is None:continue
   d=(i-x['key']%m)%m;assert x['d']==d
   assert all(t[(x['key']%m+j)%m] is not None for j in range(d))
   if mode:
    # Every successful search path must not trigger RH early termination.
    assert all(t[(x['key']%m+j)%m]['d']>=j for j in range(d))
   worst[mode]=max(worst[mode],d)
  assert sum(x['status']=='插入' for x in v['rows'])==len(expected)
  for k,q in zip(a['queries'],v['q']):
   assert q['found']==(k in expected);nq+=1
   if k in expected:
    ix=next(i for i,x in enumerate(t) if x and x['key']==k);assert q['probes']==(ix-k%m)%m+1
   else:
    path=[t[(k%m+j)%m] for j in range(m)];stop=next((j for j,x in enumerate(path) if x is None or (mode and x['d']<j)),m-1);assert q['probes']==stop+1
    early+=q['stop']=='提前终止'
 assert [x is None for x in o[0]['t']]==[x is None for x in o[1]['t']]
 assert sum(x['d'] for x in o[0]['t'] if x)==sum(x['d'] for x in o[1]['t'] if x)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#m').fill('4');t.locator('#a').fill('-1 3 7 2 10 7');t.locator('#q').fill('-1 7 10 2 3 19');assert not t.locator('#table tr').count();t.locator('#go').click();assert '4/4' in t.locator('#result').inner_text() and '4/6' in t.locator('#result').inner_text()
  t.locator('#q').fill('bad');t.locator('#go').click();assert not t.locator('#table tr').count() and t.locator('#err').inner_text()
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh insert-only histories,',nq,'queries verified against set membership and path invariant;',early,'early terminations; maximum displacements',worst,'actual dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
