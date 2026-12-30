import sys,json,subprocess,heapq,random
from pathlib import Path
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text());assert len(arc)==120
def generate(n,s,k):
 def rand():
  nonlocal s;s=(1664525*s+1013904223)%2**32;return s/2**32
 a=[]
 for i in range(n):
  row=[]
  for j in range(n):
   row.append(1 if k=='open' else None if k=='blocks' and rand()<.24 else 1+int(rand()*9))
  a.append(row)
 a[0][0]=a[-1][-1]=1;return a
def reference(g,s,t,mode):
 H,W=len(g),len(g[0]);a=sum(g,[]);m=min(v for v in a if v is not None)
 def h(i):return 0 if mode=='dijkstra' else m*(abs(i%W-t%W)+abs(i//W-t//W))
 def adj(i):
  x,y=i%W,i//W
  for u,v in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
   if 0<=u<W and 0<=v<H and a[v*W+u] is not None:yield v*W+u
 pq=[(h(s),s,0)];d={s:0};parents={s:None};expanded=[];done=set()
 while pq:
  score,i,c=heapq.heappop(pq)
  if i in done or c!=d[i]:continue
  expanded.append(i);done.add(i)
  if i==t:break
  for j in adj(i):
   v=c+a[j]
   if j not in done and v<d.get(j,float('inf')):
    d[j]=v;parents[j]=i;heapq.heappush(pq,(v+h(j),j,v))
 path=[]
 if t in done:
  i=t
  while i is not None:path.insert(0,i);i=parents[i]
 return dict(cost=d.get(t),path=path,expanded=expanded,count=len(expanded),min=m)
def check(g,s,t,ast,dij):
 for mode,a in [('astar',ast),('dijkstra',dij)]:
  ref=reference(g,s,t,mode);assert a==ref,(mode,a,ref)
  if a['path']:
   path=a['path'];W=len(g[0]);assert path[0]==s and path[-1]==t and all(abs(i%W-j%W)+abs(i//W-j//W)==1 for i,j in zip(path,path[1:]))
   assert sum(g[i//W][i%W] for i in path[1:])==a['cost']
 assert ast['cost']==dij['cost']
for row in arc:
 g=generate(row['n'],row['seed'],row['type']);assert row['grid']==g;check(g,0,row['n']**2-1,row['a'],row['d'])
for k in ['open','weighted','blocks']:
 r=[x for x in arc if x['type']==k];print(k,len(r),sum(x['a']['cost'] is None for x in r),sum(x['a']['count'] for x in r),sum(x['d']['count'] for x in r))
r=random.Random(659);cases=[[[[0]],0,0],[[[0,None],[None,0]],0,3],[[[0,0],[0,0]],0,3]]
for h,w in [(1,30),(30,1),(2,5),(5,2),(10,10),(30,30)]:
 for _ in range(12):
  grid=[[None if r.random()<.15 else r.randint(0,10) for _ in range(w)] for y in range(h)]
  s,t=r.randrange(h*w),r.randrange(h*w);grid[s//w][s%w]=0;grid[t//w][t%w]=0;cases.append([grid,s,t])
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([g,s,t])=>['astar','dijkstra'].map(k=>m.solve(g,s,t,k)))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for (g,s,t),(a,b) in zip(cases,out):check(g,s,t,a,b)
print(len(arc),'archived +',len(cases),'extra grids: independent heap-based search, exact costs/path/expanded order, zero and disconnected cases')
