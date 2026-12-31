from pathlib import Path
import os,sys,json,hashlib,random,subprocess,heapq
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p765-dary-heap-comparisons'
rng=random.Random(765);cases=[dict(seed=rng.randint(0,2**32-1),n=rng.randint(1,400),mode=rng.choice(['bulk','mixed','repeat'])) for _ in range(180)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>{let ops=M.generate(x.seed,x.n,x.mode);return {ops,r:[M.heapRun(ops,2),M.heapRun(ops,4)]}})))"],input=json.dumps(cases),text=True,cwd=p))
def ops_for(seed,n,mode):
 def rand():
  nonlocal seed;seed=(1664525*seed+1013904223)%(2**32);return seed//256
 ops=[];sz=0
 for i in range(n):
  if mode=='bulk' or not sz or rand()%100<60:
   ops.append(dict(op='in',key=rand()%(5 if mode=='repeat' else 1000)));sz+=1
  else:ops.append(dict(op='out'));sz-=1
 return ops+[dict(op='out')]*sz
def hole_sim(ops,d):
 a=[];counts=[];outs=[];ins=ext=total=0
 for op in ops:
  cmp=0;v=None
  if op['op']=='in':
   k=op['key'];i=len(a);a.append(None)
   while i:
    parent=(i-1)//d;cmp+=1
    if k>=a[parent]:break
    a[i]=a[parent];i=parent
   a[i]=k;ins+=cmp
  else:
   v=a[0];outs.append(v);k=a.pop()
   if a:
    i=0
    while (i*d+1)<len(a):
     kids=list(range(i*d+1,min(len(a),i*d+1+d)));c=min(kids,key=lambda j:a[j]);cmp+=len(kids)
     if a[c]>=k:break
     a[i]=a[c];i=c
    a[i]=k
   ext+=cmp
  total+=cmp;counts.append((cmp,total,len(a),v))
  assert all(a[(i-1)//d]<=x for i,x in enumerate(a) if i)
 return counts,outs,ins,ext,total
nops=0;wins=[0,0,0]
for a,z in zip(cases,out):
 ops=ops_for(a['seed'],a['n'],a['mode']);assert ops==z['ops'];nops+=len(ops);heap=[];heapout=[]
 for op in ops:
  if op['op']=='in':heapq.heappush(heap,op['key'])
  else:heapout.append(heapq.heappop(heap))
 for d,r in zip((2,4),z['r']):
  checks,vals,ins,ext,total=hole_sim(ops,d);assert vals==heapout==r['out'] and (ins,ext,total)==(r['ins'],r['ext'],r['total'])
  assert [(q['cmp'],q['total'],q['size'],q['value']) for q in r['rows']]==checks
 b,q=[r['total'] for r in z['r']];wins[0 if b<q else 1 if q<b else 2]+=1
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#seed').fill('0');t.locator('#n').fill('20');t.locator('#mode').select_option('repeat');assert not t.locator('#table tr').count();t.locator('#go').click();ops=ops_for(0,20,'repeat');binary_count,quad_count=[hole_sim(ops,d)[4] for d in (2,4)];assert f'{binary_count} / {quad_count}' in t.locator('#result').inner_text() and t.locator('#table tbody tr').count()==len(ops)
  t.locator('#n').fill('401');t.locator('#go').click();assert not t.locator('#table tr').count() and t.locator('#err').inner_text()
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'new seeded workloads',nops,'operations per arity, independent hole-percolation counters and heapq extraction; binary/4ary/tied counts',wins,'real dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
