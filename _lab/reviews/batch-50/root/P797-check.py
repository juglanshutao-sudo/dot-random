from pathlib import Path
import os,sys,json,hashlib,random,subprocess,bisect,heapq,collections
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p797-replacement-selection-runs'
rng=random.Random(797);cases=[dict(seed=rng.randint(0,2**32-1),n=rng.randint(1,500),m=rng.randint(1,64),mode=rng.choice(['random','asc','desc','repeat'])) for _ in range(200)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>{let a=M.data(x.seed,x.n,x.m,x.mode),b=M.blocks(a,x.m),r=M.replacement(a,x.m);return {a,b,r,out:M.merge(r.runs)}})))"],input=json.dumps(cases),text=True,cwd=p))
def generate(x):
 t=x['seed'];a=[]
 for i in range(x['n']):
  t=(1664525*t+1013904223)%(2**32);m=x['mode'];a.append(i if m=='asc' else x['n']-i if m=='desc' else (t//256)%(5 if m=='repeat' else 10000))
 return a
def sorted_runs(a,m):
 active=sorted(a[:m]);frozen=[];runs=[];idx=len(active);run=[]
 while active:
  val=active.pop(0);run.append(val)
  if idx<len(a):
   new=a[idx];idx+=1
   bisect.insort(active if new>=val else frozen,new)
  assert len(active)+len(frozen)<=m
  if not active:
   runs.append(run);run=[];active=frozen;frozen=[]
 return runs
tot=0;wins=[0,0,0]
for x,z in zip(cases,out):
 a=generate(x);assert a==z['a'];m=x['m'];b=[sorted(a[i:i+m]) for i in range(0,len(a),m)];r=sorted_runs(a,m);assert b==z['b'] and r==z['r']['runs'];assert z['r']['peak']==min(m,len(a));assert list(heapq.merge(*r))==sorted(a)==z['out'];assert collections.Counter(y for run in r for y in run)==collections.Counter(a);tot+=len(a);wins[0 if len(b)<len(r) else 1 if len(r)<len(b) else 2]+=1
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri());t.locator('#seed').fill('0');t.locator('#n').fill('13');t.locator('#m').fill('4');t.locator('#mode').select_option('asc');assert not t.locator('#table tr').count();t.locator('#go').click();assert '4 / 1' in t.locator('#result').inner_text()
  t.locator('#mode').select_option('desc');t.locator('#go').click();assert '4 / 4' in t.locator('#result').inner_text()
  t.locator('#m').fill('0');t.locator('#go').click();assert not t.locator('#table tr').count() and t.locator('#err').inner_text()
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'new seeded workloads',tot,'keys; independent sorted active/frozen lists and heapq merge exact, fixed/replacement/tie shorter run counts',wins,'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
