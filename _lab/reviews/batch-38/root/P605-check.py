from pathlib import Path
import sys,json,subprocess,itertools,random,os,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p605-bounded-change'
def half(a):
 q={}
 for counts in itertools.product(*(range(s['c']+1) for s in a)):
  amount=sum(s['v']*n for s,n in zip(a,counts));q[amount]=min(q.get(amount,float('inf')),sum(counts))
 return q
def check(a,t,d):
 l=half(a[:len(a)//2]);r=half(a[len(a)//2:]);v=min((k+r[t-x] for x,k in l.items() if t-x in r),default=None);assert d['optCount']==v
 assert len(d['greedy'])==len(a) and all(0<=n<=s['c'] for n,s in zip(d['greedy'],a))
 assert sum(s['v']*n for s,n in zip(a,d['greedy']))==t-d['remaining']
 if d['remaining']==0:assert d['greedyCount']==sum(d['greedy'])>=v
 else:assert d['greedyCount'] is None
 if v is not None:assert len(d['opt'])==len(a) and sum(d['opt'])==v and sum(s['v']*n for s,n in zip(a,d['opt']))==t and all(0<=n<=s['c'] for n,s in zip(d['opt'],a))
data=json.loads((p/'evidence/experiment.json').read_text())
for d in data:check(d['a'],d['t'],d)
rng=random.Random(605);cases=[]
for i in range(180):
 n=rng.randrange(1,7);a=[dict(v=v,c=rng.randrange(9)) for v in rng.sample(range(1,101),n)];cases.append(dict(a=a,t=rng.randrange(201)))
out=json.loads(subprocess.check_output(['node','-e',"const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>m.solve(c.a,c.t))))"],cwd=p,input=json.dumps(cases),text=True))
for c,d in zip(cases,out):check(c['a'],c['t'],d)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#example').click();assert '失败（余 1）' in t.locator('#result').inner_text() and '最优 3 枚' in t.locator('#result').inner_text();t.locator('#t').fill('0');assert '变更' in t.locator('#result').inner_text();t.locator('#go').click();assert '最优 0 枚' in t.locator('#result').inner_text();t.locator('#t').fill('201');t.locator('#go').click();assert '目标' in t.locator('#err').inner_text();assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print('216 archived + 180 fresh meet-in-middle bounded stock optimal/witness; two offline viewports/stock failure/zero/invalid PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
