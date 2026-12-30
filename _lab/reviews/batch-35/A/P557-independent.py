from common import *
import math
def optimum(a,c):
 n=len(a); dp=[(n+1,0)]*(1<<n); dp[0]=(1,0)
 for s in range(1,1<<n):
  best=(n+1,0)
  for i,x in enumerate(a):
   if s>>i&1:
    k,u=dp[s^(1<<i)]
    new=(k,u+x) if u+x<=c else (k+1,x)
    best=min(best,new)
  dp[s]=best
 return dp[-1][0]
def ff(a,c,order):
 bins=[];loads=[];checks=0
 for i in order:
  for j,x in enumerate(loads):
   checks+=1
   if x+a[i]<=c:bins[j].append(i);loads[j]+=a[i];break
  else:bins.append([i]);loads.append(a[i])
 return bins,checks
def check(a,c,r):
 for key in ['ff','ffd','opt']:
  bs=r[key];assert sorted(i for b in bs for i in b)==list(range(len(a)))
  assert all(sum(a[i] for i in b)<=c for b in bs)
 for key,order,ch in [('ff',list(range(len(a))),'checksFF'),('ffd',sorted(range(len(a)),key=lambda i:(-a[i],i)),'checksFFD')]:
  bs,k=ff(a,c,order);assert r[key]==bs and r[ch]==k
 o=optimum(a,c);assert len(r['opt'])==o and r['lower']==math.ceil(sum(a)/c)
 return o
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='9cf63ff8342b8f7180006b9048bcd677fff1d38dfe9f504ab20580bc20454f97'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==74
 for d in raw:
  assert check(d['a'],d['c'],d)==d['oracle']['bins']
 rng=random.Random(557);cases=[[[1],1],[[10]*12,10],[[1]*12,12],[[6,5,3,2,2,2],10],[[4,4,6,6],10]]
 for _ in range(60):
  c=rng.randint(1,1000);cases.append([[rng.randint(1,c) for j in range(rng.randint(1,12))],c])
 got=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(([a,c])=>({...M.solve(a,c),oracle:M.oracle(a,c)}))))')
 for (a,c),r in zip(cases,got):assert check(a,c,r)==r['oracle']['bins']
 print('PASS 74 archived +65 new',sum(1<<len(a) for a,c in cases)+sum(1<<d['n'] for d in raw),'independent lexicographic DP states; FF/FFD exact order/first-fit/metrics and optimal packing witnesses')
