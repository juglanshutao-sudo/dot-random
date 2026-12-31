import pathlib,sys,subprocess,json,math,random,collections
from common import freeze,browsers
from oracles49 import second_walk,lcs,issubseq,descendants
p=pathlib.Path(sys.argv[1]);num=int(p.name[1:4]);freeze(p,sys.argv[2]);rng=random.Random(4901+num);cases=[]
if num==781:
 for i in range(150):
  keys=[''.join(rng.choice('ab😀中<>') for _ in range(rng.randrange(1,10))) for x in range(rng.randrange(0,70))]
  queries=[''.join(rng.choice('ab😀中<>') for _ in range(rng.randrange(0,10))) for x in range(20)]+keys[:20];cases.append([keys,queries])
 code='x=>{let a=m.make(x[0]),b=m.compress(a);return [a,b,m.stats(a),m.stats(b),x[1].map(y=>[m.lookup(a,y),m.lookup(b,y)])]}'
elif num==782:
 for i in range(200):
  n=rng.randrange(1,10);e=[(u,v,rng.randrange(0,12)) for u in range(n) for v in range(n) if rng.random()<.28];cases.append([n,e,rng.randrange(n),rng.randrange(n)])
 code='x=>m.solve(...x)'
elif num==783:
 for i in range(180):
  s=''.join(rng.choice('ab中😀<>') for _ in range(rng.randrange(0,33)));t=''.join(rng.choice('ab中😀<>') for _ in range(rng.randrange(0,33)));cases.append([s,t])
 code='x=>m.solve(Array.from(x[0]),Array.from(x[1]))'
else:
 for i in range(200):
  n=rng.randrange(1,51);par=[rng.randrange(i) for i in range(1,n)];a=[rng.randrange(-30,31) for _ in range(n)];ops=[dict(op='q' if rng.random()<.6 else 'u',v=rng.randrange(n),x=rng.randrange(-30,31)) for _ in range(rng.randrange(0,120))];cases.append([a,par,ops])
 code='x=>m.solve(...x)'
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map({code})))'],input=json.dumps(cases).encode()))
for inp,out in zip(cases,v):
 if num==781:
  keys,qs=inp;a,b,sa,sb,rs=out
  def collect(tree,compressed):
   words=[];nodes=0;edges=0;symbols=0;maxlabel=0
   def walk(v,prefix,root=False):
    nonlocal nodes,edges,symbols,maxlabel
    nodes+=1
    if v['term']:words.append(prefix)
    assert root or not compressed or v['term'] or len(v['edges'])!=1
    assert len({e['label'][0] for e in v['edges']})==len(v['edges'])
    for e in v['edges']:
     lab=e['label'];assert lab
     edges+=1;symbols+=len(lab);maxlabel=max(maxlabel,len(lab));walk(e['to'],prefix+''.join(lab))
   walk(tree,'',True);return set(words),dict(nodes=nodes,edges=edges,symbols=symbols,maxLabel=maxlabel)
  for tr,comp,s in [(a,False,sa),(b,True,sb)]:
   words,stats=collect(tr,comp);assert words==set(keys) and stats==s
  prefixes={''}|{k[:j] for k in keys for j in range(1,len(k)+1)}
  assert sa['nodes']==len(prefixes) and sb['nodes']<=sa['nodes'] and sb['symbols']==sa['symbols']
  for q,(x,y) in zip(qs,rs):assert x['found']==y['found']==(q in keys) and y['visits']<=x['visits']
 elif num==782:
  n,e,a,b=inp;limit=3*n*max([w for u,v,w in e],default=0);reach=[set() for _ in range(limit+1)];reach[0].add(a)
  vals=[]
  for cost in range(limit+1):
   # fixed point for zero-weight edges
   while True:
    old=len(reach[cost]);reach[cost].update(v for u,v,w in e if w==0 and u in reach[cost])
    if len(reach[cost])==old:break
   if b in reach[cost]:vals.append(cost)
   if len(vals)==2:break
   for u,v,w in e:
    if w and cost+w<=limit and u in reach[cost]:reach[cost+w].add(v)
  assert vals==second_walk(n,e,a,b,True)
  got=[r for r in [out['first'],out['second']] if r is not None];assert [x['c'] for x in got]==vals
  d={(u,v):w for u,v,w in e}
  for r in got:
   path=r['path'];assert path[0]==a and path[-1]==b and sum(d[u,v] for u,v in zip(path,path[1:]))==r['c']
 elif num==783:
  a,b=inp;r=''.join(out['out']);assert issubseq(a,r) and issubseq(b,r)
  assert len(r)==len(a)+len(b)-lcs(a,b)
  for i in range(len(a)+1):
   for j in range(len(b)+1):assert out['d'][i][j]==len(a[i:])+len(b[j:])-lcs(a[i:],b[j:])
 else:
  a,pa,ops=inp;now=a[:];n=len(a);order=out['order']
  assert sorted(order)==list(range(n))
  for i in range(n):
   expected=descendants(pa,n,i);assert set(order[out['tin'][i]:out['tout'][i]])==set(expected)
  for op,row in zip(ops,out['rows']):
   v=op['v']
   if op['op']=='u':now[v]=op['x']
   else:assert row['result']==sum(now[i] for i in descendants(pa,n,v))
  assert out['vals']==now
print('independent oracle',num,len(cases),'PASS',flush=True)
tests={
 781:({'a':'car cart cat 中文 中华 😀x 😀xy','q':'car ca cart 😀x 😀'},'节点 ',{'a':'x'*33}),
 782:({'n':'4','s':'0','t':'3','a':'0>1:1 0>2:1 1>3:1 2>3:1 1>1:2'},'最短 2；严格第二短 4',{'n':'0'}),
 783:({'a':'a😀b','b':'😀bc'},'最短长度 4',{'a':'x'*33}),
 784:({'a':'5 -2 3 7 1','p':'0 0 1 1','o':'q:1 u:3:-1 q:1 q:0'},'查询答案：6 / -2 / 6',{'o':'q:9'})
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
