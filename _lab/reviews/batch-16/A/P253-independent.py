import sys,json,gzip,hashlib,subprocess,math,bisect,collections,itertools
from pathlib import Path
p=Path(sys.argv[1]).resolve()
def rng(seed):
 mod=2**32
 def draw(n):
  nonlocal seed
  while True:
   seed=(seed+0x9e3779b9)%mod;x=seed
   x=((x^(x>>16))*0x21f0aaad)%mod;x=((x^(x>>15))*0x735a2d97)%mod;x=x^(x>>15)
   if x<(mod//n)*n:return x%n
 return draw
def verify(w,k,seed,r):
 n=len(w);total=sum(w);tab=r['table'];assert tab['total']==total and tab['cdf']==list(itertools.accumulate(w))
 mass=[0]*n;cuts=tab['cut'];as_=tab['alias'];assert len(cuts)==len(as_)==n
 for i,(c,a) in enumerate(zip(cuts,as_)):
  assert 0<=c<=total and 0<=a<n
  mass[i]+=c;mass[a]+=total-c
 assert mass==[x*n for x in w],(w,mass)
 assert r['prob']==[v/total for v in w]
 a=rng(seed);b=rng(seed^0xe37d19a3);alias=[];cdf=[];comparisons=0
 for _ in range(k):
  i=a(n);u=a(total);alias.append(i if u<cuts[i] else as_[i])
  x=b(total);target=bisect.bisect_right(tab['cdf'],x);cdf.append(target)
  # Implicit binary decision tree for index target; count branches based on target location.
  l=0;hi=n-1
  while l<hi:
   m=(l+hi)//2;comparisons+=1
   if target<=m:hi=m
   else:l=m+1
 for key,ids,comp,randoms in [('alias',alias,k,2*k),('cdf',cdf,comparisons,k)]:
  counts=[0]*n
  for i in ids:counts[i]+=1
  assert r[key]==dict(samples=ids,counts=counts,comparisons=comp,randomInts=randoms)
raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0]
archive=json.loads(raw);assert len(archive)==144
for r in archive:
 n=r['n'];kind=r['type'];w=[1 if kind=='uniform' else int(i%3!=0) if kind=='zeros' else (10000 if i==0 else 1) if kind=='skew' else i+1 for i in range(n)]
 assert r['w']==w;verify(w,r['k'],r['seed'],r)
cases=[[w,k,s] for w in [[1],[0,1,0],[1,0,0],[0,0,1000000], [1000000]*128,[0]*127+[1],list(range(128))] for k in [1,20000] for s in [0,4294967295]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.run(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for (w,k,s),r in zip(cases,out):verify(w,k,s,r)
print('144 archived +',len(cases),'boundary; exact alias column mass, independently replayed rejection draws/bisect CDF paths and counts; gzip SHA verified')
