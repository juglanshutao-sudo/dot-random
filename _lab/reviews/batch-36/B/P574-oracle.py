import json,itertools,math,subprocess,random
from functools import lru_cache
from reference import rgs
@lru_cache(None)
def bell(n):
 if n==0:return 1
 return sum(math.comb(n-1,k)*bell(k)for k in range(n))
@lru_cache(None)
def count(r,k):
 return sum(math.comb(r,j)*bell(j)*k**(r-j)for j in range(r+1))
def rank(a):
 k=0;v=0
 for i,x in enumerate(a):
  v+=x*count(len(a)-i-1,k)
  if x==k:k+=1
 return v
def unrank(n,v):
 a=[];k=0
 for i in range(n):
  for x in range(k+1):
   q=count(n-i-1,k+(x==k))
   if v<q:a.append(x);k+=x==k;break
   v-=q
  else:raise AssertionError('rank range')
 return a
if __name__=='__main__':
 cases=[]
 for n in range(8):
  cases += [(n,str(i),list(a))for i,a in enumerate(rgs(n))]
 rng=random.Random(654)
 for n in [10,15,20,25]:
  vals=[0,bell(n)-1]+[rng.randrange(bell(n))for _ in range(20)]
  cases += [(n,str(v),unrank(n,v))for v in vals]
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(([n,v,a])=>{let x=m.make(n),r=m.rank(a,x),u=m.unrank(BigInt(v),x);return{total:String(x.total),rank:String(r.value),a:u.a,value:String(u.value),steps:r.steps.map(z=>({k:z.k,skip:String(z.skip),v:String(z.v)}))}})))"
 # JS replacer unnecessary all bigint converted.
 rows=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (n,v,a),q in zip(cases,rows):
  assert v==str(rank(a))==q['rank']==q['value'] and q['a']==a and int(q['total'])==bell(n)
  x=0
  for i,t in enumerate(q['steps']):
   k=len(set(a[:i]));skip=a[i]*count(n-i-1,k);x+=skip;assert t=={'k':k,'skip':str(skip),'v':str(x)}
 print('PASS',len(cases),'fresh cases, explicit RGS lexicographic enumeration n0–7 and independent Bell binomial completion counts up to n25')
