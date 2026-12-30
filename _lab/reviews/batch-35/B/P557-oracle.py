import json,math,itertools,random,subprocess
from pathlib import Path
def optimum(a,C):
 # exact lexicographic bitmask DP: minimal opened bin count and smallest used last-bin load over permutations
 n=len(a);dp=[(n+1,C)]*(1<<n);dp[0]=(1,0)
 for m in range(1,1<<n):
  best=(n+1,C)
  for i,x in enumerate(a):
   if m>>i&1:
    k,last=dp[m^(1<<i)]
    candidate=(k,last+x)if last+x<=C else(k+1,x)
    if candidate<best:best=candidate
  dp[m]=best
 return dp[-1][0]
def check(r):
 a,C=r['a'],r['c'];n=len(a);v=optimum(a,C)
 assert len(r['opt'])==r['oracle']['bins']==v
 for k in ['ff','ffd','opt']:
  b=r[k];assert sorted(itertools.chain.from_iterable(b))==list(range(n)) and all(sum(a[i]for i in t)<=C for t in b)
  assert len(b)>=v
 for k,o in [('ff',list(range(n))),('ffd',sorted(range(n),key=lambda i:(-a[i],i)))]:
  bins=[];checks=0
  for i in o:
   for b in bins:
    checks+=1
    if sum(a[j]for j in b)+a[i]<=C:b.append(i);break
   else:bins.append([i])
  assert bins==r[k] and checks==r['checksFF'if k=='ff'else'checksFFD']
 assert r['lower']==math.ceil(sum(a)/C)
if __name__=='__main__':
 rs=json.load(open('evidence/experiment.json'))
 for r in rs:check(r)
 rng=random.Random(5941);cases=[([rng.randint(1,15)for _ in range(rng.randint(1,12))],15) for i in range(25)]
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(([a,c])=>({a,c,...m.solve(a,c),oracle:m.oracle(a,c)}))))"
 extra=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),capture_output=True,text=True,check=True).stdout)
 for r in extra:check(r)
 print('PASS',len(rs),'archive +',len(extra),'fresh bin-packing via independent lexicographic bitmask DP, both greedy exact order and every capacity assignment')
