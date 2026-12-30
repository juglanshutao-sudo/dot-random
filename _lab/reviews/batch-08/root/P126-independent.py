from pathlib import Path
import json,sys,heapq,math
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==120
tot={};unreachable=0
for row in rows:
 n=row['n'];g=sum(row['grid'],[]);start=0;target=n*n-1
 def nbr(i):
  x,y=i%n,i//n
  for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
   a,b=x+dx,y+dy
   if 0<=a<n and 0<=b<n and g[b*n+a] is not None:yield b*n+a
 def solve(a):
  mini=min(x for x in g if x is not None)
  h=lambda i:mini*(2*(n-1)-i%n-i//n) if a else 0
  dist={0:0};parent={};heap=[(h(0),0)];seen=set();seq=[]
  while heap:
   _,i=heapq.heappop(heap)
   if i in seen:continue
   seen.add(i);seq.append(i)
   if i==target:break
   for j in nbr(i):
    v=dist[i]+g[j]
    if j not in seen and v<dist.get(j,math.inf):dist[j]=v;parent[j]=i;heapq.heappush(heap,(v+h(j),j))
  path=[]
  if target in seen:
   i=target;path=[i]
   while i: i=parent[i];path.append(i)
   path.reverse()
  return (dist.get(target) if path else None),path,seq
 a=solve(True);d=solve(False)
 assert a[0]==d[0]
 for key,x in [('a',a),('d',d)]:
  raw=row[key];assert x[0]==raw['cost'] and x[1]==raw['path'] and x[2]==raw['expanded'] and len(x[2])==raw['count']
  if x[1]:assert x[1][0]==start and x[1][-1]==target and all(j in list(nbr(i)) for i,j in zip(x[1],x[1][1:])) and sum(g[i] for i in x[1][1:])==x[0]
 unreachable+=a[0] is None
 t=tot.setdefault(row['type'],[0,0,0]);t[0]+=1;t[1]+=len(a[2]);t[2]+=len(d[2])
print('120 weighted grid experiments: independent priority-heap oracle confirms cost, full paths and expansion sequences; unreachable',unreachable,'totals',tot)
