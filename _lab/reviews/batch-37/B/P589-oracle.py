import json,heapq,random,subprocess
from fractions import Fraction
def optimum(n,a):
 N=1<<n;d=[float('inf')]*N;d[0]=0;q=[(0,0)]
 while q:
  v,m=heapq.heappop(q)
  if v!=d[m]:continue
  if m==N-1:return v
  for s in a:
   k=m|s['mask'];w=v+s['cost']
   if w<d[k]:d[k]=w;heapq.heappush(q,(w,k))
 return None
def check(n,a,r):
 assert r['optCost']==optimum(n,a)
 full=(1<<n)-1;mask=0;greedy=[];cost=0;steps=[]
 while mask!=full:
  opts=[(Fraction(s['cost'],(s['mask']&~mask).bit_count()),i)for i,s in enumerate(a) if s['mask']&~mask]
  if not opts:break
  _,i=min(opts);new=a[i]['mask']&~mask;mask|=new;greedy.append(i);cost+=a[i]['cost'];steps.append({'j':i,'added':new,'gain':new.bit_count(),'cost':cost})
 assert r['greedy']==greedy and r['steps']==steps and r['missing']==full&~mask
 assert r['greedyCost']==(cost if mask==full else None)
 if r['optCost'] is not None:
  union=0
  for i in r['opt']:union|=a[i]['mask']
  assert union==full and sum(a[i]['cost']for i in r['opt'])==r['optCost']
if __name__=='__main__':
 rows=json.load(open('evidence/experiment.json'))
 for r in rows:check(r['n'],r['a'],r)
 rng=random.Random(775);cases=[]
 for _ in range(43):
  n=rng.randint(1,10);a=[{'cost':rng.randint(1,25),'mask':rng.randint(1,(1<<n)-1)}for i in range(rng.randint(1,14))];cases.append([n,a])
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(c=>m.solve(...c))))"
 extra=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (n,a),r in zip(cases,extra):check(n,a,r)
 print('PASS',len(rows),'archived +',len(extra),'fresh covers, independent Dijkstra coverage states and exact Fraction greedy ties/trace/witness')
