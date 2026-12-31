import pathlib,sys,subprocess,json,math,random,collections
from common import freeze,browsers
from oracles48 import minimax_bottleneck,palindromes,downward_paths
p=pathlib.Path(sys.argv[1]);num=int(p.name[1:4]);freeze(p,sys.argv[2]);rng=random.Random(4801+num);cases=[]
from heap48 import heap_sim
if num==765:
 for i in range(150):
  seed=rng.randrange(2**32);n=rng.randrange(1,400);mode=rng.choice(['bulk','mixed','repeat']);cases.append([seed,n,mode])
 code='x=>{let o=m.generate(...x);return [o,m.heapRun(o,2),m.heapRun(o,4)]}'
elif num==766:
 for i in range(180):
  n=rng.randrange(1,18);e=[(u,v,rng.randrange(0,31)) for u in range(n) for v in range(u+1,n) if rng.random()<.3];cases.append([n,e,rng.randrange(n),rng.randrange(n)])
 code='x=>m.solve(...x)'
elif num==767:
 for i in range(200):
  a=''.join(rng.choice('ab中😀<>') for _ in range(rng.randrange(0,55)));cases.append([a])
 cases.extend([['a'*160],['😀中😀'],['a\u0301a']])
 code='x=>m.solve(Array.from(x[0]))'
else:
 for i in range(200):
  n=rng.randrange(1,51);par=[rng.randrange(i) for i in range(1,n)];a=[rng.randrange(-5,6) for _ in range(n)];cases.append([a,par,rng.randrange(-10,11)])
 code='x=>m.solve(...x)'
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map({code})))'],input=json.dumps(cases).encode()))
for inp,out in zip(cases,v):
 if num==765:
  ops,b,q=out;assert b==heap_sim(ops,2) and q==heap_sim(ops,4)
  ref=[];expected=[]
  for o in ops:
   if o['op']=='in':ref.append(o['key'])
   else:
    x=min(ref);ref.remove(x);expected.append(x)
  assert b['out']==q['out']==expected
 elif num==766:
  n,e,s,t=inp;ans=minimax_bottleneck(n,e,s);assert out['cost']==ans[t]
  if ans[t] is not None:
   path=out['path'];assert path[0]==s and path[-1]==t;costs={frozenset((u,v)):c for u,v,c in e}
   assert max([costs[frozenset((a,b))] for a,b in zip(path,path[1:])],default=0)==ans[t]
  for row in out['rows']:assert row['dist'][row['u']]==ans[row['u']]
 elif num==767:
  a=inp[0];ref=palindromes(a);assert {x['text']:x['count'] for x in out['words']}==ref and out['total']==sum(ref.values())
  words={x['id']:x['text'] for x in out['words']};words[1]=''
  for x in out['words']:
   assert x['len']==len(x['text']);s=x['text'];link=max([s[i:] for i in range(1,len(s)+1) if s[i:]==s[i:][::-1]],key=len)
   assert words[x['link']]==link
 else:
  a,pa,t=inp;ref=downward_paths(a,pa,t);assert out['count']==len(ref)
  for end,record in enumerate(out['records']):
   assert record['count']==sum(v==end for u,v in ref)
print('independent oracle',num,len(cases),'PASS',flush=True)
tests={
 765:({'seed':'247','n':'17'},'总比较数：',{'n':'0'}),
 766:({'n':'5','s':'0','t':'4','a':'0-1:2 1-4:9 0-2:5 2-3:5 3-4:5'},'最小瓶颈 5',{'n':'0'}),
 767:({'a':'😀中😀<>'},'不同回文 5 个；出现总次数 6',{'a':'x'*161}),
 768:({'a':'0 1 -1 -1 1','p':'0 0 1 2','target':'0'},'符合路径 5 条',{'p':'0 2 0 1'})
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
