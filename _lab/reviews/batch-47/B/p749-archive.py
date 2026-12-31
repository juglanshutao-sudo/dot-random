import pathlib,sys,json,math,statistics,bisect
p=pathlib.Path(sys.argv[1])
def heights(n,seed,prob):
 h=[]
 for i in range(n):
  z=1
  while z<10:
   seed=(seed*1664525+1013904223)%2**32
   if seed/2**32>=prob:break
   z+=1
  h.append(z)
 return h
def walks(levels,key):
 pos=-1;cmp=hops=drops=0
 for i,layer in enumerate(reversed(levels)):
  for x in layer[bisect.bisect_right(layer,pos):]:
   cmp+=1
   if x==key:return cmp,hops,drops
   if x>key:break
   pos=x;hops+=1
  if i<len(levels)-1:drops+=1
 return cmp,hops,drops
def binary(n,key):
 lo,hi=0,n-1;count=0
 while lo<=hi:
  m=(lo+hi)//2;count+=1
  if 2*m==key:return count
  if 2*m<key:lo=m+1
  else:hi=m-1
 return count
data=[json.loads(x) for x in (p/'evidence/experiment.log').read_text().splitlines() if x.startswith('{')]
assert len(data)==12
for row in data:
 n,pb=row['n'],row['p'];levels=[0]*10;maxh=[];succ=[];miss=[];hops=[];drops=[];bs=[];bm=[]
 for s in range(1,41):
  h=heights(n,s*2654435761%2**32,pb);maxh.append(max(h));lay=[[2*i for i,x in enumerate(h) if x>l] for l in range(max(h))]
  for j,x in enumerate(lay):levels[j]+=len(x)
  for q in range(0,2*n,2):
   a,b,c=walks(lay,q);succ.append(a);hops.append(b);drops.append(c);bs.append(binary(n,q))
  for q in range(1,2*n,2):
   miss.append(walks(lay,q)[0]);bm.append(binary(n,q))
 assert row['meanHeightAtLeast']==[x/40 for x in levels]
 assert all(abs(a-b)<1e-12 for a,b in zip(row['expectedHeightAtLeast'],[n*pb**i for i in range(10)]))
 for k,v in [('meanMaxHeight',maxh),('skipSuccess',succ),('skipMiss',miss),('skipSuccessHops',hops),('skipSuccessDrops',drops),('binarySuccess',bs),('binaryMiss',bm)]:assert abs(row[k]-statistics.mean(v))<1e-9,(row,k,statistics.mean(v))
print('12 archived matrices × 40 seeds independently reproduced')
