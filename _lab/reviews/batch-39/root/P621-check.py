from pathlib import Path
import sys,json,subprocess,random,os,hashlib,collections
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p621-misra-gries'
def check(a,k,d):
 # Token cancellation: remove one token of each existing distinct label plus incoming label.
 tokens=[];rounds=0;peak=0
 for x in a:
  unique=set(tokens)
  if x in unique or len(unique)<k:tokens.append(x)
  else:
   for y in unique:tokens.remove(y)
   rounds+=1
  peak=max(peak,len(set(tokens)))
 q=collections.Counter(tokens);exact=collections.Counter(a);heavy=sorted(x for x,f in exact.items() if f*(k+1)>len(a))
 assert dict(d['counters'])==dict(q);assert dict(d['exact'])==dict(exact) and dict(d['verified'])=={x:exact[x] for x in q};assert d['rounds']==rounds and d['peak']==peak and d['decrements']==rounds*k;assert d['heavy']==heavy;assert set(d['miss'])==set(exact)-set(q)
 assert sum(q.values())==len(a)-(k+1)*rounds
 for x,f in exact.items():assert 0<=f-q[x]<=rounds
 assert max(f-q[x] for x,f in exact.items())==d['err']
data=json.loads((p/'evidence/experiment.json').read_text());rng=random.Random(621);cases=[dict(a=[rng.randrange(1+seed%40) for _ in range(rng.randrange(1,301))],k=1+seed%12) for seed in range(160)]
out=json.loads(subprocess.check_output(['node','-e',"const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>{let r=m.solve(c.a,c.k);return {...r,counters:[...r.counters],verified:[...r.verified],exact:[...r.exact]}})))"],cwd=p,input=json.dumps(cases),text=True))
for c in data:check(c['a'],c['k'],c)
for c,d in zip(cases,out):check(c['a'],c['k'],d)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#a').fill('1,2,3,1,1,1,1');t.locator('#k').fill('2');assert '变更' in t.locator('#result').inner_text();t.locator('#go').click();assert '二遍确定高频 1' in t.locator('#result').inner_text();t.locator('#k').fill('0');t.locator('#go').click();assert '计数器' in t.locator('#err').inner_text();assert not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archive +',len(out),'fresh token-cancellation, exact frequency and error certificate; dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
