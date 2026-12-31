import pathlib,sys,subprocess,json,math,random,collections,bisect
from common import freeze,browsers
from oracles52 import max_product,min_pal_insert,sub,tree_xor,lcs
p=pathlib.Path(sys.argv[1]);num=int(p.name[1:4]);freeze(p,sys.argv[2]);rng=random.Random(5201+num);cases=[]
from gallop52 import gallop_counts
if num==829:
 for i in range(180):
  a=sorted(rng.sample(range(-600,601),rng.randrange(0,257)));b=sorted(rng.sample(range(-600,601),rng.randrange(0,257)));cases.append([a,b])
 code='x=>[m.linear(...x),m.gallop(...x)]'
elif num==830:
 for i in range(180):cases.append([[rng.randrange(-20,21) for _ in range(rng.randrange(1,101))]])
 cases.append([[10000]*100])
 code='x=>m.solve(x[0].map(BigInt))'
elif num==831:
 for i in range(180):cases.append([''.join(rng.choice('ab😀中<>') for _ in range(rng.randrange(0,49)))])
 code='x=>m.solve(Array.from(x[0]))'
else:
 for i in range(200):
  n=rng.randrange(1,51);pa=[rng.randrange(i) for i in range(1,n)];weights=[rng.randrange(2**32) for _ in pa];qs=[(rng.randrange(n),rng.randrange(n)) for _ in range(rng.randrange(0,120))];cases.append([pa,weights,qs])
 code='x=>m.solve(...x)'
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map({code}),(k,v)=>typeof v==="bigint"?String(v):v))'],input=json.dumps(cases).encode()))
for inp,out in zip(cases,v):
 if num==829:
  a,b=inp;x,y=out;truth=sorted(set(a)&set(b));assert x['out']==y['out']==truth
  tr=gallop_counts(a,b);assert y['trace']==tr and y['cmp']==sum(t['cmp'] for t in tr)
  # each comparison = next current pair in sorted merging, no repeated target.
  # Count via archived trace independently reconstruct exact current pointer advancement.
  i=j=0
  for q in x['trace']:
   assert q['x']==a[i] and q['y']==b[j]
   if a[i]<=b[j]:i+=1
   if b[j]==q['x'] or b[j]<q['x']:j+=1
  assert x['cmp']==len(x['trace']) and (i==len(a) or j==len(b))
 elif num==830:
  a=inp[0];assert int(out['best'])==max_product(a)
  assert math.prod(a[out['left']:out['right']+1])==int(out['best'])
  for r in out['rows']:
   i=r['i'];values=[math.prod(a[j:i+1]) for j in range(i+1)]
   assert int(r['hi']['v'])==max(values) and int(r['lo']['v'])==min(values)
 elif num==831:
  a=inp[0];ref=min_pal_insert(a);r=''.join(x['c'] for x in out['out']);original=''.join(x['c'] for x in out['out'] if x['orig'])
  assert out['cost']==ref and len(r)==len(a)+ref and r==r[::-1] and original==a
  for i in range(len(a)+1):
   for j in range(i,len(a)+1):assert out['d'][i][j]==min_pal_insert(a[i:j])
 else:
  pa,w,qs=inp;n=len(pa)+1;path,weights=tree_xor(n,[(v,i,x) for i,(v,x) in enumerate(zip(pa,w),1)],qs)
  assert out['prefix']==[path(0,i) for i in range(n)]
  for (a,b),r in zip(qs,out['rows']):
   assert r['value']==path(a,b) and r['path'][0]==a and r['path'][-1]==b
   got=0
   for x in r['edgeWeights']:got^=x
   assert got==r['value']
print('independent oracle',num,len(cases),'PASS',flush=True)
tests={
 829:({'a':'-5 0 4 7 9','b':'-9 -5 -2 0 3 7 10 20'},'交集 3 项',{'a':'1 1'}),
 830:({'a':'-2 0 -3 -4 2'},'最大乘积 24',{'a':'x'}),
 831:({'a':'a😀中'},'最少插入 2 个',{'a':'x'*49}),
 832:({'p':'0 0 1','w':'4294967295 1 2147483648','q':'2-3 1-1 0-3'},'路径 XOR：2147483646 / 0 / 2147483647',{'q':'0-9'})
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
