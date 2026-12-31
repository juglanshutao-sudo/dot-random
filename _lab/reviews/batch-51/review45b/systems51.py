import pathlib,sys,subprocess,json,math,random,collections,itertools
from common import freeze,browsers
from oracles51 import feedback_min,alternating,tree_moments
p=pathlib.Path(sys.argv[1]);num=int(p.name[1:4]);freeze(p,sys.argv[2]);rng=random.Random(5101+num);cases=[]
if num==813:
 for i in range(180):
  a=[rng.randrange(-20,21) for _ in range(rng.randrange(1,129))];qs=[(l,rng.randrange(l,len(a))) for l in [rng.randrange(len(a)) for q in range(30)]];cases.append([a,qs])
 code='x=>{let a=m.sparse(x[0]),b=m.segment(x[0]);return [a,b,x[1].map(([l,r])=>[m.sparseQuery(a,l,r),m.segQuery(b,l,r)])]}'
elif num==814:
 for i in range(180):
  n=rng.randrange(1,13);e=[(u,v) for u in range(n) for v in range(u+1,n) if rng.random()<.3];cases.append([n,e])
 code='x=>m.solve(...x)'
elif num==815:
 for i in range(150):cases.append([[rng.randrange(-8,9) for _ in range(rng.randrange(1,121))]])
 for i in range(30):cases.append([[rng.randrange(-3,4) for _ in range(rng.randrange(1,13))]])
 code='x=>m.solve(x[0])'
else:
 for i in range(200):
  n=rng.randrange(1,51);pa=[rng.randrange(i) for i in range(1,n)];cases.append([pa])
 code='x=>m.solve(x[0])'
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map({code})))'],input=json.dumps(cases).encode()))
def forest_by_count(n,e,removed):
 keep=set(range(n))-set(removed);adj={v:set() for v in keep};edges=0
 for a,b in e:
  if a in keep and b in keep:adj[a].add(b);adj[b].add(a);edges+=1
 comps=0
 while keep:
  start=keep.pop();todo=[start];comps+=1
  while todo:
   u=todo.pop();new=adj[u]&keep;keep-=new;todo.extend(new)
 return edges==n-len(removed)-comps
def valid_alt(xs):
 signs=[(b>a)-(b<a) for a,b in zip(xs,xs[1:])]
 return all(signs) and all(a!=b for a,b in zip(signs,signs[1:]))
for inp,out in zip(cases,v):
 if num==813:
  a,qs=inp;s,t,res=out;n=len(a)
  assert s['levels']==[[min(a[i:i+2**k]) for i in range(n-2**k+1)] for k in range(n.bit_length())]
  assert s['build']==s['cells']-n and t['cells']==2*n-1 and t['build']==n-1
  for (l,r),(x,y) in zip(qs,res):
   assert x['value']==y['value']==min(a[l:r+1])
   for z in [x,y]:
    assert set(i for a,b in z['cover'] for i in range(a,b+1))==set(range(l,r+1))
    assert z['cmp']==len(z['cover'])-1
   assert x['cmp']==(0 if (r-l+1)&(r-l)==0 else 1)
   assert sum(b-a+1 for a,b in y['cover'])==r-l+1
 elif num==814:
  n,e=inp
  ref=next(k for k in range(n+1) if any(forest_by_count(n,e,r) for r in itertools.combinations(range(n),k)))
  assert out['count']==ref==len(out['removed']) and forest_by_count(n,e,out['removed'])
 elif num==815:
  a=inp[0];p0=out['path'];assert len(p0)==out['best'] and all(i<j for i,j in zip(p0,p0[1:])) and valid_alt([a[i] for i in p0])
  signs=[(b>a)-(b<a) for a,b in zip(a,a[1:]) if b!=a];ref=1+(bool(signs)+sum(x!=y for x,y in zip(signs,signs[1:])))
  assert out['best']==ref
  if len(a)<=12:assert ref==max(len(x) for k in range(len(a)+1) for x in itertools.combinations(a,k) if valid_alt(x))
 else:
  pa=inp[0];n=len(pa)+1;ref=tree_moments(n,[(p0,i,1) for i,p0 in enumerate(pa,1)])
  assert list(zip(out['S'],out['Q']))==ref
  assert sum(out['Q'])%2==0
print('independent oracle',num,len(cases),'PASS',flush=True)
tests={
 813:({'a':'8 3 7 -4 5','q':'0-4 1-3 2-2'},'比较总数 ',{'q':'0-8'}),
 814:({'n':'5','a':'0-1 1-2 2-0 2-3 3-4 4-2'},'最少删除 1 个',{'a':'0-0'}),
 815:({'a':'1 1 4 2 8 8 3'},'最长长度 5',{'a':'x'}),
 816:({'p':'0 0 1 1 2'},'最小平方矩 ',{'p':'0 2'})
}
def exercise(page,w):
 params,exp,bad=tests[num]
 for k,val in params.items():page.fill('#'+k,val)
 page.click('#go');a=page.locator('#result').inner_text();assert exp in a,(a,exp)
 assert page.locator('#table tbody tr').count()>0
 for k,v in bad.items():page.fill('#'+k,v)
 page.click('#go');assert page.locator('#err').inner_text() and page.locator('#table tbody tr').count()==0
 return a
browsers(p,exercise)
