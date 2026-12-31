import pathlib,sys,subprocess,json,random,os,itertools,gzip,hashlib
from playwright.sync_api import sync_playwright
p=pathlib.Path(sys.argv[1]);num=int(p.name[1:4]);rng=random.Random(0x45B)
cases=[];fn=''
if num==717:
 fn='simulate'
 for i in range(100):
  n=rng.randint(1,200);size=0;ops=[]
  for j in range(n):
   v=1 if size==0 or rng.random()<.65 else -1
   ops.append(v);size+=v
  for pol in ['2','1.5','chunk']:cases.append([ops,pol])
elif num==718:
 fn='decompose'
 for n in range(1,13):
  for q in [0,.1,.3,.7,1]:
   for z in range(4):
    cases.append([n,[(i,j) for i in range(n) for j in range(i+1,n) if rng.random()<q]])
elif num==719:
 fn='sliding'
 for i in range(200):
  n=rng.randint(1,80);cases.append([[rng.randint(-8,8) for x in range(n)],rng.randint(1,n)])
else:
 fn='solve'
 for i in range(160):
  n=rng.randint(1,31);p2=[];avail=[0];deg=[0]*n
  for j in range(1,n):
   par=rng.choice(avail);p2.append(par);deg[par]+=1
   if deg[par]==2:avail.remove(par)
   avail.append(j)
  cases.append([[rng.randint(-12,12) for j in range(n)],p2])
if num==717:cases.extend([[([1]*200+[-1]*190+[1]*10),pol] for pol in ['2','1.5','chunk']])
if num==720:cases.extend([[[-8,-1,-7],[0,0]],[[2],[ ]]])
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(x=>m.{fn}(...x))))'],input=json.dumps(cases).encode()))
for inp,out in zip(cases,v):
 if num==717:
  ops,pol=inp;slots=[];size=total=events=peak=0
  for op,row in zip(ops,out['rows']):
   old=len(slots);moved=0
   if op==1 and size==old:
    new=old+4 if pol=='chunk' else max(1,old+1,(2*old if pol=='2' else (3*old+1)//2))
    slots=[None]*new;moved=old;total+=old;events+=1
   size+=op;peak=max(peak,len(slots)-size)
   assert row==dict(size=size,capacity=len(slots),moved=moved,total=total,slack=len(slots)-size)
  assert [out[k] for k in ['size','capacity','total','peak','events']]==[size,len(slots),total,peak,events]
 elif num==718:
  n,e=inp;adj=[set() for _ in range(n)]
  for a,b in e:adj[a].add(b);adj[b].add(a)
  core=[0]*n
  for k in range(n):
   live=set(range(n))
   while True:
    gone={i for i in live if len(adj[i]&live)<k}
    if not gone:break
    live-=gone
   for i in live:core[i]=k
  assert out['core']==core,(inp,out,core)
  assert sorted(r['v'] for r in out['rows'])==list(range(n))
 elif num==719:
  a,k=inp;expected=[sum(u>v for i,u in enumerate(a[j:j+k]) for v in a[j+i+1:j+k]) for j in range(len(a)-k+1)]
  assert [r['inv'] for r in out]==expected
  for i,r in enumerate(out[1:],1):
   assert r['remove']==sum(a[i-1]>x for x in a[i:i+k-1])
   assert r['add']==sum(x>a[i+k-1] for x in a[i:i+k-1])
 else:
  w,pa=inp;adj=[[] for _ in w]
  for j,i in enumerate(pa,1):adj[i].append(j);adj[j].append(i)
  sums=[]
  for i in range(len(w)):
   stack=[(i,[i])]
   while stack:
    j,path=stack.pop();sums.append(sum(w[x] for x in path))
    stack.extend((x,path+[x]) for x in adj[j] if x not in path)
  assert out['best']==max(sums) and sum(w[x] for x in out['path'])==out['best']
  assert all(b in adj[a] for a,b in zip(out['path'],out['path'][1:]))
print('independent cases',num,len(cases),'PASS')
tests={717:({'a':'+5 -3 +6'},'复制总数：7 / 11 / 4',{'a':'-1'}),718:({'n':'5','k':'2','a':'0-1 1-2 2-0 2-3 3-4'},'2 核：0、1、2；退化度 2',{'a':'0-0'}),719:({'a':'4 1 1 0 2','k':'3','pick':'2'},'窗口 2：2 个逆序；最少 1',{'k':'0'}),720:({'a':'-9 5 7 -2','p':'0 0 1'},'最大权和 7',{'p':'0 0 0'})}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in [1440,320]:
  c=b.new_context(viewport={'width':w,'height':900},offline=True);page=c.new_page();errors=[];remote=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:remote.append(r.url) if not r.url.startswith(('file:','data:')) else None)
  page.goto((p/'index.html').as_uri());params,exp,bad=tests[num]
  for k,val in params.items():page.fill('#'+k,val)
  page.click('#go');actual=page.locator('#result').inner_text();assert exp in actual,(actual,exp)
  assert page.locator('#table tbody tr').count()>0
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for k,val in bad.items():page.fill('#'+k,val)
  page.click('#go');assert page.locator('#err').inner_text() and page.locator('#table tbody tr').count()==0
  assert not errors and not remote
  print(w,'PASS',actual);c.close()
 b.close()
