from common import *
import itertools
def check(A,r):
 n=len(A); assert all(len(row)==n for row in A)
 maxs=0
 # dynamic subset clique test (last-added vertex) differs from author's per-mask pair checking
 bits=[sum(1<<j for j,x in enumerate(row) if x) for row in A]; valid=bytearray(1<<n);valid[0]=1
 for s in range(1,1<<n):
  b=s&-s;rest=s^b;i=b.bit_length()-1
  if valid[rest] and rest&~bits[i]==0: valid[s]=1;maxs=max(maxs,s.bit_count())
 for k in ('best','exact'):
  c=r[k]; assert len(c)==len(set(c))==maxs and all(A[i][j] for i,j in itertools.combinations(c,2))
 assert r['subsets']==1<<n and r['nodes']>0
 return maxs
def gen(n,d,s):
 A=[[False]*n for _ in range(n)]
 for i,j in itertools.combinations(range(n),2):
  s=(1664525*s+1013904223)%2**32; A[i][j]=A[j][i]=s*100<d*2**32
 return A
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='eb224b4d019574f48915939855851e51f3bd75544127d1d9d0ec0897e669f247'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==72
 for r in raw:
  A=gen(r['n'],r['density'],r['seed']);assert A==r['A'];check(A,r)
 rng=random.Random(541);cases=[gen(n,d,rng.randrange(2**32)) for n in [1,2,5,9,14] for d in [0,25,75,100]]
 cases += [gen(rng.randint(3,14),rng.randrange(101),rng.randrange(2**32)) for _ in range(24)]
 out=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(M.solve)))')
 for A,r in zip(cases,out):check(A,r)
 print('PASS',len(raw),len(cases),'graphs independent subset DP',sum(1<<len(A) for A in cases+[r['A'] for r in raw]),'subsets total')
