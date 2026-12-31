import pathlib,sys,subprocess,json,random,itertools,math
from common import freeze,browsers
from oracles55 import list_search,shortest_superstring,distinct_pal,connected_k
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2]);rng=random.Random(5501+n);cases=[]
if n==877:
 for _ in range(135):
  size=rng.randrange(1,65);q=[rng.randrange(size)for _ in range(rng.randrange(1,601))];cases.append([size,q])
 code='x=>["fixed","front","transpose"].map(k=>m.solve(...x,k))'
elif n==878:
 for _ in range(90):cases.append([[''.join(rng.choice('abc') for _ in range(rng.randrange(1,7)))for __ in range(rng.randrange(1,8))]])
 cases += [[['abc','bc','a','abc']],[['abc','bca','cab']],[['a'+c for c in 'bcdefghijklm']]]
 code='x=>m.solve(x[0])'
elif n==879:
 for _ in range(140):cases.append([''.join(rng.choice('ab😀中<>')for _ in range(rng.randrange(0,13)))])
 cases += [['x'*80],[''.join(chr(0x1000+i)for i in range(80))]]
 code='x=>m.solve(x[0])'
else:
 for _ in range(160):
  nn=rng.randrange(1,14);perm=[0]+rng.sample(range(1,nn),nn-1);pa=[None]*(nn-1)
  for i in range(1,nn):pa[perm[i]-1]=perm[rng.randrange(i)]
  cases.append([[rng.randrange(-24,25)for _ in range(nn)],pa,rng.randrange(1,nn+1)])
 code='x=>m.solve(...x)'
results=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map({code}),(k,v)=>typeof v==="bigint"?String(v):v))'],input=json.dumps(cases).encode()))
for inp,z in zip(cases,results):
 if n==877:
  size,q=inp
  for mode,got in zip(['fixed','mtf','transpose'],z):
   c,s,end,tr=list_search(list(range(size)),q,mode)
   assert (got['comparisons'],got['swaps'])==(c,s)
   for t,v,row in zip(tr,q,got['trace']):assert row==dict(v=v,c=t[1],s=t[2],order=t[3])
 elif n==878:
  a=inp[0]
  if len(a)<=7:assert z['len']==len(shortest_superstring(a)),(a,z)
  else:assert z['len']==24
  assert z['len']==len(z['text']) and all(t in z['text'] for t in a)
  assert sorted(z['path'])==list(range(len(z['a'])))
  for i,s in enumerate(z['a']):
   for j,t in enumerate(z['a']):assert z['o'][i][j]==max([0]+[k for k in range(1,min(len(s),len(t))+1)if s[-k:]==t[:k]])
 elif n==879:
  s=inp[0]
  if len(s)<20:
   assert int(z['count'])==distinct_pal(s)
   for i in range(len(s)):
    for j in range(i,len(s)):assert int(z['dp'][i][j])==distinct_pal(s[i:j+1]),(s,i,j)
  else:assert int(z['count'])==80
 else:
  w,pa,k=inp;nn=len(w);edges=[(a,i+1) for i,a in enumerate(pa)]
  b=z['best'];q=b['seq'];assert b['sum']==connected_k(nn,edges,w,k) and sum(w[i]for i in q)==b['sum'] and len(q)==len(set(q))==k and sum(a in q and v in q for a,v in edges)==k-1
  def desc(i):return [i]+sum([desc(j+1)for j,a in enumerate(pa)if a==i],[])
  for i,state in enumerate(z['states']):
   ds=desc(i);eb=[(a,v)for a,v in edges if a in ds and v in ds]
   for j,row in enumerate(state):
    if j==0:assert row is None;continue
    vals=[sum(w[t]for t in q)for q in itertools.combinations(ds,j)if i in q and sum(a in q and v in q for a,v in eb)==j-1]
    assert (row['sum'] if row else None)==(max(vals) if vals else None)
if n==877:
 archive=json.loads((p/'evidence/experiment.json').read_text());state=90771
 def rand():
  global state
  state=(1664525*state+1013904223)%2**32
  return state>>8
 for r in archive:
  size=r['n'];kind=r['kind'];q=[]
  for i in range(240):
   if kind=='rotation':v=i%size
   elif kind=='hot':v=size-1 if rand()%10<8 else rand()%size
   elif kind=='phase':v=(size-1 if i<120 else 0)if rand()%10<8 else rand()%size
   else:v=rand()%size
   q.append(v)
  assert r['q']==q
  assert r['metrics']==[list(list_search(list(range(size)),q,k)[:2])for k in ['fixed','mtf','transpose']]
 print('archive',len(archive),'full sequences independently replayed + LCG exact',flush=True)
print(n,len(cases),'independent fresh cases PASS',flush=True)
def exercise(page,w):
 if n==877:params={'n':'5','q':'4 4 3 0 4'};bad={'q':'8'}
 elif n==878:params={'a':'abc bca cab bc abc'};bad={'a':'中文'}
 elif n==879:params={'a':'ab😀ba'};bad={'a':'x'*81}
 else:params={'w':'-3 9 2 8 -7','p':'0 0 1 1','k':'3'};bad={'k':'0'}
 for k,v in params.items():page.fill('#'+k,v)
 page.click('#go');a=page.locator('#result').inner_text()
 if n==877:
  exp=[list_search(list(range(5)),[4,4,3,0,4],t)[0]for t in ['fixed','mtf','transpose']];assert a=='比较 '+' / '.join(map(str,exp)),(a,exp)
 elif n==878:assert a.startswith('最短长度 5：') and all(x in a.split('：')[1]for x in ['abc','bca','cab'])
 elif n==879:assert a==f"不同非空回文 {distinct_pal(params['a'])} 个"
 else:assert a=='最大权 14；恰选 3',a
 assert page.locator('#table tbody tr').count()>0
 for k,v in bad.items():page.fill('#'+k,v)
 page.click('#go');assert page.locator('#err').inner_text() and page.locator('#table tbody tr').count()==0
 return a
if '--oracle-only' not in sys.argv:browsers(p,exercise)
