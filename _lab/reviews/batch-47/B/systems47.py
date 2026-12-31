import pathlib,sys,subprocess,json,math,random,collections,bisect
from common import freeze,browsers
from oracles47 import exact_walk,two_intervals,subtree_freq
p=pathlib.Path(sys.argv[1]);num=int(p.name[1:4]);freeze(p,sys.argv[2]);rng=random.Random(4701+num);cases=[]
if num==749:
 for i in range(180):
  keys=[rng.randrange(-100,101) for x in range(rng.randrange(0,128))];seed=rng.randrange(2**32);prob=rng.choice([.25,.5,.75]);queries=[rng.randrange(-100,101) for x in range(20)]+keys[:10];cases.append([keys,seed,prob,queries])
 code='x=>{let b=m.build(x[0],x[1],x[2]);return [b,x[3].map(q=>m.search(b,q))]}'
elif num==750:
 for i in range(180):
  n=rng.randrange(1,9);e=[(u,v,rng.randrange(-9,10)) for u in range(n) for v in range(n) if rng.random()<.4];cases.append([n,e,rng.randrange(n),rng.randrange(n),rng.randrange(13)])
 code='x=>m.solve(...x)'
elif num==751:
 for i in range(160):
  a=[rng.randrange(-12,13) for _ in range(rng.randrange(2,23))];l=rng.randrange(1,len(a)//2+1);cases.append([a,l])
 code='x=>m.solve(...x)'
else:
 for i in range(200):
  n=rng.randrange(1,51);par=[rng.randrange(i) for i in range(1,n)];colors=[rng.randrange(8) for _ in range(n)];cases.append([colors,par])
 code='x=>m.solve(...x)'
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map({code})))'],input=json.dumps(cases).encode()))
for inp,out in zip(cases,v):
 if num==749:
  keys,seed,prob,qs=inp;b,rs=out
  hs={}
  for key in dict.fromkeys(keys):
   height=1
   while height<10:
    seed=(1664525*seed+1013904223)%2**32
    if seed/2**32>=prob:break
    height+=1
   hs[key]=height
  s=sorted(hs);assert b['sorted']==s
  assert [x['h'] for x in b['nodes']]==[hs[k] for k in s]
  for lev in range(10):
   expected=[i for i,k in enumerate(s) if hs[k]>lev];idx=b['head'][lev];got=[]
   while idx!=-1:
    got.append(idx);assert len(got)<=len(s);idx=b['nodes'][idx]['next'][lev]
   assert got==expected
  for q,r in zip(qs,rs):
   assert r['found']==(q in hs)
   # independent sorted layered walk from sentinel
   pos=-math.inf;cmp=hops=drops=0;done=False
   for lev in range(b['height']-1,-1,-1):
    for x in [x for x in s if hs[x]>lev and x>pos]:
     cmp+=1
     if x==q:done=True;break
     if x>q:break
     pos=x;hops+=1
    if done:break
    if lev>0:drops+=1
   assert [r['cmp'],r['hops'],r['drops']]==[cmp,hops,drops],(q,r,cmp,hops,drops)
 elif num==750:
  n,e,a,b,k=inp
  for t,row in enumerate(out['dp']):
   expected=exact_walk(n,e,t,a)
   assert row==[None if math.isinf(x) else x for x in expected]
  ref=exact_walk(n,e,k,a)[b]
  assert out['best']==(None if math.isinf(ref) else ref)
  if not math.isinf(ref):
   path=out['path'];ed={(u,v):w for u,v,w in e};assert path[0]==a and path[-1]==b and len(path)==k+1
   assert sum(ed[u,v] for u,v in zip(path,path[1:]))==ref
 elif num==751:
  a,l=inp;ref=two_intervals(a,l);assert out['best']==ref
  (i,j),(k,m)=out['path'];assert j-i+1>=l and m-k+1>=l and j<k and sum(a[i:j+1])+sum(a[k:m+1])==ref
  for row in out['rows']:
   z=row['split'];left=max(sum(a[i:j]) for i in range(z+1) for j in range(i+l,z+2));right=max(sum(a[i:j]) for i in range(z+1,len(a)) for j in range(i+l,len(a)+1));assert row['value']==left+right
 else:
  colors,pa=inp;ref=subtree_freq(pa,colors);assert len(out['records'])==len(ref)
  for record,counts in zip(out['records'],ref):
   f=sorted([k,v] for k,v in counts.items());mx=max(counts.values());assert record['freq']==f and record['max']==mx and record['mass']==sum(counts.values()) and record['distinct']==len(counts) and record['modes']==sorted(k for k,v in counts.items() if v==mx)
  assert out['total']==sum(r['moves'] for r in out['records'])
print('independent oracle',num,len(cases),'PASS',flush=True)
tests={
 749:({'a':'7 -3 7 12 1','q':'7 0 -3','seed':'284'},'唯一键 4',{'seed':'-1'}),
 750:({'n':'4','s':'0','t':'2','k':'4','a':'0>1:2 1>2:-3 2>1:1 2>3:4'},'最小代价 -3',{'k':'13'}),
 751:({'a':'-5 7 -4 6 2 -9 10','l':'2'},'最大双段和 12',{'l':'4'}),
 752:({'a':'1 2 1 3 2 1','p':'0 0 1 1 2','v':'1'},'子树 #1：2 种颜色；最高频 2 次',{'v':'7'})
}
def exercise(page,w):
 params,exp,bad=tests[num]
 for k,val in params.items():page.fill('#'+k,val)
 page.click('#go');a=page.locator('#result').inner_text();assert exp in a,(a,exp)
 assert page.locator('#table tbody tr').count()>0
 for k,v in bad.items():page.fill('#'+k,v)
 page.click('#go');assert page.locator('#err').inner_text() and page.locator('#table tbody tr').count()==0
 return a
if '--oracle-only' not in sys.argv:browsers(p,exercise)
