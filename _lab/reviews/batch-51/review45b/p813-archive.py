import pathlib,sys,json
p=pathlib.Path(sys.argv[1]);data=[json.loads(l) for l in (p/'evidence/experiment.log').read_text().splitlines() if l.startswith('{')];assert len(data)==27
def segment_blocks(n,l,r):
 # recursively split boundary intervals independently using a worklist
 stack=[(0,n-1)];count=0
 while stack:
  a,b=stack.pop()
  if b<l or a>r:continue
  if l<=a and b<=r:count+=1;continue
  c=(a+b)//2;stack.extend([(a,c),(c+1,b)])
 return count
for row in data:
 n,q,mode=row['n'],row['q'],row['mode'];cells=sum(n-2**i+1 for i in range(n.bit_length()));sbuild=cells-n;gbuild=n-1;cost=[0,0];wins=[0,0,0]
 for t in range(1,31):
  seed=t*2654435761%2**32
  def rng(k):
   global seed
   seed=(1664525*seed+1013904223)%2**32
   return (seed>>8)%k
  for i in range(n):rng(2001)
  c=[0,0]
  for i in range(q):
   if mode=='short':l=rng(n);r=min(n-1,l+rng(4))
   elif mode=='wide':l=rng(n//4+1);r=n-1-rng(n//4+1)
   else:a,b=rng(n),rng(n);l=min(a,b);r=max(a,b)
   k=r-l+1;c[0]+=int(k&(k-1)!=0);c[1]+=segment_blocks(n,l,r)-1
  cost=[a+b for a,b in zip(cost,c)]
  x,y=sbuild+c[0],gbuild+c[1];wins[0 if x<y else 1 if x>y else 2]+=1
 expect=[dict(build=sbuild*30,query=cost[0],cells=cells*30,total=sbuild*30+cost[0]),dict(build=gbuild*30,query=cost[1],cells=(2*n-1)*30,total=gbuild*30+cost[1])]
 assert expect==[row['sparse'],row['segment']] and wins==row['fewerTotalSparseSegmentTie'],(row,expect,wins)
print('27 archived matrices ×30 seeds independently reproduced')
