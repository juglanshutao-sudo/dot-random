import sys,pathlib,subprocess,json,random,itertools,math
from common import freeze,browsers
from oracles53 import maxinc_brute,cutcost,weighted_deg2
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2]);rng=random.Random(5322+n);cases=[]
if n==845:
 for z in range(210):
  m,k=rng.randrange(1,21),rng.randrange(1,21);a=[[0]*k for _ in range(m)]
  for i in range(m):
   for j in range(k):a[i][j]=max(a[i-1][j] if i else -20,a[i][j-1] if j else -20)+rng.randrange(3)
  cases.append([a,rng.randrange(-23,50)])
 code='x=>[m.stairs(...x),m.rowBinary(...x)]'
elif n==846:
 for _ in range(140):cases.append([[rng.randrange(-12,13) for _ in range(rng.randrange(1,13))]])
 cases+=[[[-9,-2,-3]],[list(range(1,121))]]
 code='x=>m.solve(x[0])'
elif n==847:
 for _ in range(130):
  L=rng.randrange(3,55);cases.append([L,rng.sample(range(1,L),rng.randrange(0,min(9,L)))])
 code='x=>m.solve(...x)'
else:
 for _ in range(150):
  k=rng.randrange(0,14);cases.append([[rng.randrange(i+1) for i in range(k)],[rng.randrange(-8,16) for _ in range(k)]])
 code='x=>m.solve(...x)'
out=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map({code})))'],input=json.dumps(cases).encode()))
for inp,r in zip(cases,out):
 if n==845:
  a,t=inp;truth=any(t in x for x in a);rows=len(a);cols=len(a[0]);assert all((x['found'] is not None)==truth for x in r)
  # Derive exact probe sequence from elimination frontier/binary candidate ranges
  i,j=0,cols-1
  for q in r[0]['trace']:
   assert (q['r'],q['c'],q['v'])==(i,j,a[i][j]);d=(a[i][j]>t)-(a[i][j]<t);assert q['d']==d
   if not d:break
   if d>0:j-=1
   else:i+=1
  assert r[0]['cmp']==len(r[0]['trace'])<=rows+cols-1
  i=0;lo=0;hi=cols-1
  for q in r[1]['trace']:
   k=(lo+hi)//2;assert (q['r'],q['c'],q['v'])==(i,k,a[i][k]);d=(a[i][k]>t)-(a[i][k]<t);assert q['d']==d
   if d==0:break
   if d>0:hi=k-1
   else:lo=k+1
   if lo>hi:i+=1;lo=0;hi=cols-1
  assert r[1]['cmp']==len(r[1]['trace'])
  for x in r:
   if x['found'] is not None:assert a[x['found'][0]][x['found'][1]]==t
 elif n==846:
  a=inp[0]
  if len(a)<=12:
   combos=[z for k in range(1,len(a)+1) for z in itertools.combinations(range(len(a)),k) if all(a[i]<a[j] for i,j in zip(z,z[1:]))]
   assert r['max']==max(sum(a[i] for i in z) for z in combos)
   assert r['lis']==max(map(len,combos))
   for j in range(len(a)):
    zz=[z for z in combos if z[-1]==j];assert r['sum'][j]==max(sum(a[i] for i in z) for z in zz) and r['length'][j]==max(map(len,zz))
  else:assert r['max']==7260 and r['lis']==120
  for path in [r['sumPath'],r['lisPath']]:assert all(i<j and a[i]<a[j] for i,j in zip(path,path[1:]))
  assert sum(a[i] for i in r['sumPath'])==r['max'] and len(r['lisPath'])==r['lis']
 elif n==847:
  L,c=inp;assert r['cost']==cutcost(L,c)
  assert sorted(r['order'])==sorted(c)
  done=[0,L];val=0
  for cut,q in zip(r['order'],r['rows']):
   l=max(i for i in done if i<cut);h=min(i for i in done if i>cut);val+=h-l
   assert q==dict(k=cut,left=l,right=h,cost=h-l,total=val)
   done.append(cut)
  assert val==r['cost']
 else:
  pa,w=inp;edges=[(a,i+1,b) for i,(a,b) in enumerate(zip(pa,w))];nn=len(pa)+1
  assert r['value']==weighted_deg2(nn,edges)
  selected=set(r['selected']);assert len(selected)==len(r['selected'])
  assert sum(w[i-1] for i in selected)==r['value']
  assert sorted(sum(r['paths'],[]))==list(range(nn))
  links={tuple(sorted((a,b))) for path in r['paths'] for a,b in zip(path,path[1:])}
  assert links=={(pa[i-1],i) for i in selected}

if n==845:
 import collections
 records=[json.loads(x) for x in (p/'evidence/experiment.log').read_text().splitlines() if x.startswith('{')]
 for record in records:
  m,k=record['m'],record['n'];mode=record['mode'];sums=[0,0];wins=[0,0,0]
  for seed in range(1,31):
   seed=(seed*2654435761)%2**32;state=seed;a=[[0]*k for _ in range(m)]
   for i,j in itertools.product(range(m),range(k)):
    state=(state*1664525+1013904223)%2**32
    a[i][j]=max(a[i-1][j] if i else 0,a[i][j-1] if j else 0)+(state>>8)%7
   state=seed
   def rng(q):
    global state
    state=(1664525*state+1013904223)%2**32
    return (state>>8)%q
   for _ in range(20):
    if mode=='hit':t=a[rng(m)][rng(k)]
    elif mode=='uniform':t=rng(a[-1][-1]+3)-1
    elif mode=='below':t=a[0][0]-1
    else:t=a[-1][-1]+1
    # independent index elimination and binary bisection over candidate list
    i,j=0,k-1;count1=0;found1=False
    while i<m and j>=0:
     count1+=1;v=a[i][j]
     if v==t:found1=True;break
     if v>t:j-=1
     else:i+=1
    count2=0;found2=False
    for row in a:
     cand=row
     while cand:
      c=(len(cand)-1)//2;count2+=1;v=cand[c]
      if v==t:found2=True;break
      cand=cand[:c] if v>t else cand[c+1:]
     if found2:break
    assert found1==found2==any(t in row for row in a)
    sums[0]+=count1;sums[1]+=count2;wins[(0 if count1<count2 else 1 if count1>count2 else 2)]+=1
  assert sums==record['comparisons'] and wins==record['fewerStairsBinaryTie'],(record,sums,wins)
 print('independent seeded 20 distributions x 600 queries exact archived counts PASS',flush=True)
print(n,len(cases),'independent fresh cases PASS',flush=True)
def exercise(page,width):
 data={845:({'a':'0 1 2;1 2 4;1 3 7','t':'3'},'找到目标；比较 4 / 5',{'a':'1 2;0 3'}),846:({'a':'-8 -7 9 10 1 2 3'},'最大和 19；最长长度 5',{'a':'a'}),847:({'L':'13','a':'2 5 11'},'最小代价 26',{'a':'2 2'}),848:({'p':'0 0 0 1 1 2','w':'6 5 -4 10 12 8'},'最大总边权 36',{'p':'2'})}
 vals,exp,bad=data[n]
 for k,v in vals.items(): page.fill('#'+k,v)
 page.click('#go');a=page.locator('#result').inner_text()
 # independent exact expectations from fresh input rather than copied labels
 if n==845:assert '找到目标' in a and '比较 4 / 5' in a,a
 elif n==846:assert exp in a,a
 elif n==847:assert '最小代价 '+str(cutcost(13,[2,5,11])) in a,a
 else:assert '最大总边权 '+str(weighted_deg2(7,[(x,i+1,y)for i,(x,y)in enumerate(zip([0,0,0,1,1,2],[6,5,-4,10,12,8]))])) in a,a
 assert page.locator('#table tbody tr').count()>0
 for k,v in bad.items():page.fill('#'+k,v)
 page.click('#go');assert page.locator('#err').inner_text() and page.locator('#table tbody tr').count()==0
 return a
if '--oracle-only' not in sys.argv:browsers(p,exercise)
