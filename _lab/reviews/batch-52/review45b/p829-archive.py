import pathlib,sys,json
from gallop52 import gallop_counts
p=pathlib.Path(sys.argv[1]);data=[json.loads(l) for l in (p/'evidence/experiment.log').read_text().splitlines() if l.startswith('{')]
assert len(data)==16
for row in data:
 m,n,mode=row['m'],row['n'],row['mode'];tot=[0,0];win=[0,0,0];hits=0
 for t in range(1,41):
  seed=t*2654435761%2**32
  def rand(k):
   global seed
   seed=(seed*1664525+1013904223)%2**32;return (seed>>8)%k
  def sample(k):
   s=set()
   while len(s)<k:s.add(rand(n*3))
   return sorted(s)
  if mode=='random':a,b=sample(m),sample(n)
  elif mode=='interleaved':a,b=[2*(i*n//m)+1 for i in range(m)],[2*i for i in range(n)]
  elif mode=='separated':a,b=list(range(n,n+m)),list(range(n))
  else:a,b=list(range(m)),list(range(n))
  # merge stops after last of one sorted set processed; distinct union up to smaller maximum.
  linear=len({x for x in a+b if x<=min(a[-1],b[-1])})
  gallop=sum(v['cmp'] for v in gallop_counts(a,b))
  tot[0]+=linear;tot[1]+=gallop;hits+=len(set(a)&set(b));win[0 if linear<gallop else 1 if linear>gallop else 2]+=1
 assert tot==row['totalComparisons'] and win==row['fewerLinearGallopTie'] and hits==row['totalIntersection'],(row,tot,win,hits)
print('16 archived matrices ×40 seeds independently reconstructed')
