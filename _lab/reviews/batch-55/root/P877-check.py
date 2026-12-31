from pathlib import Path
import sys,os,json,random,subprocess,hashlib,collections
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p877-self-organizing-list'
rng=random.Random(87755);cases=[]
for n in [1,2,3,8,16,31,64]:
 for i in range(28):
  m=rng.randint(1,90)
  if i%4==0:q=[n-1]*m
  elif i%4==1:q=[j%n for j in range(m)]
  elif i%4==2:q=[rng.randrange(n) for j in range(m)]
  else:q=[(n-1 if j<m//2 else 0) if rng.random()<.8 else rng.randrange(n) for j in range(m)]
  cases.append((n,q))
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([n,q])=>['fixed','front','transpose'].map(k=>M.solve(n,q,k)))))"],input=json.dumps(cases),text=True,cwd=p))
win=collections.Counter();queries=0
for (n,q),r in zip(cases,res):
 for k,got in zip(['fixed','front','transpose'],r):
  a=list(range(n));c=s=0;trace=[]
  for x in q:
   i=a.index(x);new=a.copy()
   if k=='front':new.remove(x);new.insert(0,x)
   if k=='transpose' and i:new[i-1:i+1]=[x,a[i-1]]
   pos=new.index(x);trace.append({'v':x,'c':i+1,'s':i-pos,'order':new});a=new;c+=i+1;s+=i-pos;queries+=1
  assert got=={'comparisons':c,'swaps':s,'trace':trace}
 win[tuple(i for i,x in enumerate(r) if x['comparisons']==min(m['comparisons'] for m in r))]+=1
assert any(0 in k for k in win) and any(1 in k for k in win) and any(2 in k for k in win)
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda e:net.append(e.url) if e.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#n').fill('4');t.locator('#q').fill('3 3 3 3');t.locator('#go').click();assert '16 / 7 / 10' in t.locator('#result').inner_text()
  t.locator('#q').fill('9');t.locator('#go').click();assert t.locator('#err').inner_text()
  assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),'fresh fixed/MTF/transpose workloads',queries,'complete comparisons/swaps/state traces',dict(win),'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
