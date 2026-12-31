import pathlib,sys,subprocess,json,math,random
from common import freeze,browsers
from algo_oracles import cyclic_min_mean,bounded_max,tree_path_counts,verify_robin
p=pathlib.Path(sys.argv[1]);num=int(p.name[1:4]);freeze(p,sys.argv[2]);rng=random.Random(4601+num)
cases=[]
if num==733:
 for i in range(200):
  m=rng.randrange(4,45);keys=[rng.randrange(-100,101) for x in range(rng.randrange(1,100))];queries=[rng.randrange(-100,101) for x in range(25)]+keys[:15];cases.append([keys,m,queries])
 code='x=>[false,true].map(r=>{let b=m.build(x[0],x[1],r);return [b,x[2].map(q=>m.search(b.t,q,r))]})'
elif num==734:
 for i in range(200):
  n=rng.randrange(1,8);e=[(u,v,rng.randrange(-9,10)) for u in range(n) for v in range(n) if rng.random()<.4];cases.append([n,e])
 code='x=>m.karp(...x)'
elif num==735:
 for i in range(200):
  a=[rng.randrange(-12,13) for _ in range(rng.randrange(1,35))];l=rng.randrange(1,len(a)+1);u=rng.randrange(l,len(a)+1);cases.append([a,l,u])
 code='x=>m.solve(...x)'
else:
 for i in range(200):
  n=rng.randrange(1,41);parents=[rng.randrange(i) for i in range(1,n)];pairs=[(rng.randrange(n),rng.randrange(n)) for _ in range(rng.randrange(0,120))];cases.append([parents,pairs])
 code='x=>m.solve(...x)'
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map({code})))'],input=json.dumps(cases).encode()))
for inp,out in zip(cases,v):
 if num==733:
  k,m,qs=inp;expected=list(dict.fromkeys(k))[:m]
  for j,(b,s) in enumerate(out):
   t=[x['key'] if x else None for x in b['t']];assert b['count']==len(expected)
   assert set(x for x in t if x is not None)==set(expected)
   for i,x in enumerate(b['t']):
    if x:assert x['d']==(i-x['key'])%m
   if j:verify_robin(t,expected,lambda k:k)
   for q,a in zip(qs,s):
    assert a['found']==(q in expected)
    limit=m
    for d in range(m):
     x=t[(q+d)%m]
     if x is None or x==q or (j and ((q+d)%m-x)%m<d):
      limit=d+1;break
    assert a['probes']==limit
 elif num==734:
  ref=cyclic_min_mean(*inp)
  assert out['best'] is None if ref is None else abs(out['best']-ref)<1e-10,(inp,out,ref)
 elif num==735:
  a,l,u=inp;ref,intervals=bounded_max(a,l,u);assert out['best']==ref and (out['interval'][0],out['interval'][1]+1) in intervals
  for row in out['rows']:
   r=row['r'];ref=max(sum(a[i:r]) for i in range(max(0,r-u),r-l+1));assert row['val']==ref and row['left']<=r-l
 else:
  pa,qs=inp;ref=tree_path_counts(len(pa)+1,[(x,i) for i,x in enumerate(pa,1)],qs);assert out['counts']==ref and out['sums'][0]==0
  for q in out['queries']:
   path=set();a=q['a'];b=q['b']
   while True:
    path.add(a)
    if a==0:break
    a=pa[a-1]
   while b not in path:b=pa[b-1]
   assert q['c']==b
print('independent oracle',num,len(cases),'PASS',flush=True)
tests={
 733:({'m':'5','a':'0 5 -5 1 6 11','q':'0 -5 11 6'},'占用 5/5；成功查询 3/4',{'m':'3'}),
 734:({'n':'4','a':'0>1:2 1>0:-4 2>3:-9 3>2:3 3>3:-4'},'最小平均权重 -4',{'a':'0>0:2001'}),
 735:({'a':'-5 -2 -3 -4','l':'2','u':'3'},'最大区间和 -5；区间 [1,2]',{'l':'0'}),
 736:({'p':'0 0 1 1 2','a':'3-5 4-5 3-4 0-0'},'边数 5；最大负载 2；查询 4 条',{'p':'0 2'})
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
