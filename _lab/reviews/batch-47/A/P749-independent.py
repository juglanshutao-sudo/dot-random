import sys,hashlib,json,subprocess,random,itertools,bisect
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def generate(keys,seed,p):
 unique=list(dict.fromkeys(keys));h={}
 for k in unique:
  ht=1
  while ht<10:
   seed=(seed*1664525+1013904223)&0xffffffff
   if seed/2**32>=p:break
   ht+=1
  h[k]=ht
 return h
def expected(keys,seed,p,q):
 h=generate(keys,seed,p);sortedkeys=sorted(h);N=len(h);levels=[[k for k in sortedkeys if h[k]>l] for l in range(10)]
 maxh=max(h.values(),default=1);head=[sortedkeys.index(k[0]) if k else -1 for k in levels]
 nodes=[]
 for k in sortedkeys:
  next=[]
  for L in levels[:h[k]]:
   i=bisect.bisect_right(L,k);next.append(sortedkeys.index(L[i]) if i<len(L) else -1)
  nodes.append(dict(k=k,h=h[k],next=next))
 out=[];binary=[]
 for target in q:
  p0=float('-inf');cmp=hops=drops=0;found=False
  for l in range(maxh-1,-1,-1):
   L=levels[l];start=bisect.bisect_right(L,p0);end=bisect.bisect_left(L,target)
   if end<start:end=start
   jumps=end-start;hops+=jumps;cmp+=jumps
   if jumps:p0=L[end-1]
   if end<len(L):
    cmp+=1
    if L[end]==target:found=True;break
   if l>0:drops+=1
  assert found==(target in h)
  out.append(dict(found=found,cmp=cmp,hops=hops,drops=drops))
  V=sortedkeys;steps=0
  while V:
   steps+=1;i=(len(V)-1)//2
   if V[i]==target:break
   V=V[:i] if target<V[i] else V[i+1:]
  binary.append(dict(found=(target in h),cmp=steps))
 return dict(nodes=nodes,head=head,height=maxh,sorted=sortedkeys),out,binary
rng=random.Random(749);cases=[]
for s,p0 in itertools.product([0,1,12345,2**32-1],[.25,.5,.75]):
 for n in [0,1,5,16,50,128]:
  keys=[rng.randint(-100,100) for _ in range(n)];q=keys[:10]+[rng.randint(-120,120) for _ in range(20)];cases.append([keys,s,p0,q])
for _ in range(80):
 keys=[rng.randint(-10000,10000) for j in range(rng.randrange(0,129))];s=rng.randrange(2**32);p0=rng.choice([.25,.5,.75]);q=keys[:25]+[rng.randint(-10000,10000) for j in range(20)];cases.append([keys,s,p0,q])
NQ=0
for i in range(0,len(cases),20):
 cs=cases[i:i+20]
 js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([a,s,p,q])=>{let b=m.build(a,s,p);return [b,q.map(k=>m.search(b,k)),q.map(k=>m.binary(b.sorted,k))]})))"
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cs)]))
 for (keys,s,p0,q),a in zip(cs,out):
  assert a==list(expected(keys,s,p0,q));NQ+=len(q)
print(len(cases),'exact structures from independent seeded assignment, all forward links,',NQ,'search comparisons/jumps/drops and binary comparisons via independent level-wise bisect.')
import statistics
rows=[json.loads(s) for s in (p/'evidence/experiment.log').read_text().splitlines() if s.startswith('{')]
for r in rows:
 n,prob=r['n'],r['p'];keys=list(range(0,2*n,2));q=list(range(1,2*n,2));H=[0]*10;mh=[];succ=[];miss=[];hops=[];drops=[];bs=[];bm=[]
 for j in range(1,41):
  l,s,b=expected(keys,(j*2654435761)&0xffffffff,prob,keys+q)
  for h in range(10):H[h]+=sum(v['h']>h for v in l['nodes'])
  mh.append(l['height']);succ.extend(x['cmp'] for x in s[:n]);miss.extend(x['cmp'] for x in s[n:]);hops.extend(x['hops'] for x in s[:n]);drops.extend(x['drops'] for x in s[:n]);bs.extend(x['cmp'] for x in b[:n]);bm.extend(x['cmp'] for x in b[n:])
 assert all(abs(a-b/40)<1e-10 for a,b in zip(r['meanHeightAtLeast'],H))
 assert all(abs(a-n*prob**i)<1e-10 for i,a in enumerate(r['expectedHeightAtLeast']))
 for k,v in [('meanMaxHeight',mh),('skipSuccess',succ),('skipMiss',miss),('skipSuccessHops',hops),('skipSuccessDrops',drops),('binarySuccess',bs),('binaryMiss',bm)]:assert abs(r[k]-statistics.mean(v))<1e-10
assert len(rows)==12
print('12 archival workload rows x40 seeds: independently reconstructed layer means, ideal expected tails, query/hops/drops and binary metrics')
