import pathlib,sys,subprocess,json,math,random,collections,itertools
from common import freeze,browsers
from oracles50 import steiner_enum,bracket_insertions,balanced,is_subseq,replacement_selection
p=pathlib.Path(sys.argv[1]);num=int(p.name[1:4]);freeze(p,sys.argv[2]);rng=random.Random(5001+num);cases=[]
if num==797:
 for i in range(180):
  a=[rng.randrange(-20,21) for _ in range(rng.randrange(1,501))];m=rng.randrange(1,65);cases.append([a,m])
 code='x=>{let b=m.blocks(...x),r=m.replacement(...x);return [b,r,m.merge(b),m.merge(r.runs)]}'
elif num==798:
 for i in range(160):
  n=rng.randrange(1,9);e=[(u,v,rng.randrange(0,12)) for u in range(n) for v in range(u+1,n) if rng.random()<.4];t=rng.sample(range(n),rng.randrange(1,min(5,n)+1));cases.append([n,e,t])
 code='x=>m.solve(...x)'
elif num==799:
 for i in range(180):cases.append([''.join(rng.choice('()[]{}') for _ in range(rng.randrange(0,49)))])
 code='x=>m.solve(x[0])'
else:
 for i in range(180):
  n=rng.randrange(1,11);m=rng.randrange(1,11);a=[[rng.randrange(-30,31) for _ in range(m)] for _ in range(n)];ops=[]
  for _ in range(rng.randrange(0,120)):
   r=rng.randrange(n);c=rng.randrange(m)
   if rng.random()<.48:ops.append(dict(type='u',r=r,c=c,d=rng.randrange(-30,31)))
   else:ops.append(dict(type='q',r=r,c=c,R=rng.randrange(r,n),C=rng.randrange(c,m)))
  cases.append([a,ops])
 code='x=>m.solve(...x)'
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map({code})))'],input=json.dumps(cases).encode()))
for inp,out in zip(cases,v):
 if num==797:
  a,m=inp;b,r,x,y=out;assert b==[sorted(a[i:i+m]) for i in range(0,len(a),m)]
  assert r['runs']==replacement_selection(a,m),inp
  assert r['peak']==min(m,len(a)) and x==y==sorted(a)
 elif num==798:
  n,e,t=inp;ref=steiner_enum(n,e,t);assert out['cost']==ref,(inp,out,ref)
  if ref is not None:
   es=[e[i] for i in out['selected']];assert sum(w for u,v,w in es)==ref,(inp,out,ref)
   reach={t[0]}
   while True:
    new=reach|{b for a,b,w in es if a in reach}|{a for a,b,w in es if b in reach}
    if new==reach:break
    reach=new
   assert set(t)<=reach
  if len(t)>1:
   for v0 in range(n):
    assert out['dp'][-1][v0]==steiner_enum(n,e,[*t,v0])
 elif num==799:
  s=inp[0];ref=bracket_insertions(s);assert out['cost']==ref
  t=''.join(x['c'] for x in out['out']);orig=''.join(x['c'] for x in out['out'] if x['orig']);assert balanced(t) and orig==s and len(t)==len(s)+ref and is_subseq(s,t)
 else:
  a,ops=inp;grid=[r[:] for r in a]
  for o,r in zip(ops,out['rows']):
   if o['type']=='u':grid[o['r']][o['c']]+=o['d']
   else:
    i,j,I,J=o['r'],o['c'],o['R'],o['C'];assert r['value']==sum(sum(row[j:J+1]) for row in grid[i:I+1])
    exp=[sum(sum(row[:c]) for row in grid[:r]) for r,c in [(I+1,J+1),(i,J+1),(I+1,j),(i,j)]]
    assert [x['z'] for x in r['p']]==exp
  assert out['grid']==grid
  for i in range(1,len(grid)+1):
   for j in range(1,len(grid[0])+1):
    assert out['bit'][i][j]==sum(sum(row[j-(j&-j):j]) for row in grid[i-(i&-i):i])
print('independent oracle',num,len(cases),'PASS',flush=True)
tests={
 797:({'seed':'123','n':'19','m':'4'},'归并段数 ',{'m':'0'}),
 798:({'n':'4','t':'0 1 2','a':'0-3:1 1-3:1 2-3:1 0-1:5 1-2:5'},'最小连接代价 3',{'t':'0 0'}),
 799:({'a':'([)]'},'最少插入 2 个',{'a':'x'}),
 800:({'a':'1 -2 3;4 5 -6','o':'q:0:0:1:2 u:1:2:10 q:0:1:1:2 q:1:1:1:1'},'矩形查询：5 / 10 / 5',{'o':'q:0:0:9:9'})
}
def exercise(page,w):
 params,exp,bad=tests[num]
 for k,val in params.items():page.fill('#'+k,val)
 if num==797:page.select_option('#mode',value='asc');exp='归并段数 5 / 1'
 page.click('#go');a=page.locator('#result').inner_text();assert exp in a,(a,exp)
 assert page.locator('#table tbody tr').count()>0
 for k,v in bad.items():page.fill('#'+k,v)
 page.click('#go');assert page.locator('#err').inner_text() and page.locator('#table tbody tr').count()==0
 return a
browsers(p,exercise)
