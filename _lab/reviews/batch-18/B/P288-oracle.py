import subprocess,json,math,collections
N=100000
# independent Euler linear sieve
spf=[0]*(N+1);primes=[]
for i in range(2,N+1):
 if not spf[i]:spf[i]=i;primes.append(i)
 for p in primes:
  if p>spf[i] or i*p>N:break
  spf[i*p]=p
js="const M=require('./model');let r=M.sieve(100000);console.log(JSON.stringify([Array.from(r.spf),r.primes,r.trace,Array.from({length:100000},(_,i)=>M.factor(r,i+1))]))"
a,p,trace,factors=json.loads(subprocess.check_output(['node','-e',js]))
assert a==spf and p==primes
cnt=collections.Counter(spf[i] for i in range(2,N+1) if i!=spf[i])
assert trace==[dict(p=p,newMarks=cnt[p],visits=(N-p*p)//p+1) for p in primes if p*p<=N]
for i,f in enumerate(factors,1):
 assert math.prod(f)==i and all(spf[x]==x for x in f) and f==sorted(f)
print('PASS independent linear sieve all100001 entries, 9592 primes, all100000 factorizations and trace counters')
