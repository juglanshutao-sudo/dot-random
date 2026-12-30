import json,math,heapq,random,subprocess
from pathlib import Path
def oracle(grid,start,goal):
 w=len(grid[0]);h=len(grid);a=sum(grid,[])
 # Independent Dijkstra heapq, tie ignored for optimum cost.
 Q=[(0,start)];dist={start:0}
 def neighbors(i):
  x=i%w;y=i//w
  return [yy*w+xx for xx,yy in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)] if 0<=xx<w and 0<=yy<h and a[yy*w+xx]is not None]
 while Q:
  d,i=heapq.heappop(Q)
  if d!=dist[i]:continue
  if i==goal:return d
  for j in neighbors(i):
   z=d+a[j]
   if z<dist.get(j,math.inf):dist[j]=z;heapq.heappush(Q,(z,j))
 return None
def check(grid,s,t,r):
 a=sum(grid,[]);w=len(grid[0]);d=oracle(grid,s,t)
 assert r['cost']==d
 path=r['path'];expanded=r['expanded'];assert len(expanded)==len(set(expanded))==r['count']
 assert expanded[0]==s and all(a[x]is not None for x in expanded)
 if d is None:assert not path and t not in expanded
 else:
  assert path[0]==s and path[-1]==t and expanded[-1]==t and sum(a[x]for x in path[1:])==d
  assert all(abs(x%w-y%w)+abs(x//w-y//w)==1 for x,y in zip(path,path[1:]))
  assert len(path)==len(set(path))
# raw schema loaded below
def trace(grid,s,t,astar):
 w,h=len(grid[0]),len(grid);a=sum(grid,[]);mi=min(x for x in a if x is not None);H=lambda i:mi*(abs(i%w-t%w)+abs(i//w-t//w))if astar else 0
 Q=[(H(s),s,0)];D={s:0};seen=set();P={};exp=[]
 while Q:
  f,i,d=heapq.heappop(Q)
  if i in seen or d!=D[i]:continue
  seen.add(i);exp.append(i)
  if i==t:break
  for j in [i+1 if i%w<w-1 else -1,i-1 if i%w else -1,i+w,i-w]:
   if 0<=j<len(a)and a[j]is not None and j not in seen:
    z=d+a[j]
    if z<D.get(j,math.inf):D[j]=z;P[j]=i;heapq.heappush(Q,(z+H(j),j,z))
 path=[]
 if t in seen:
  x=t;path=[x]
  while x in P:x=P[x];path.append(x)
  path.reverse()
 return dict(cost=D.get(t),path=path,expanded=exp,count=len(exp),min=mi)
rows=json.loads(Path('evidence/experiment.json').read_text())
assert len(rows)==120
for row in rows:
 g=row['grid'];s=0;t=row['n']**2-1
 for mode,k in [(True,'a'),(False,'d')]:
  r=row[k];check(g,s,t,r);assert r==trace(g,s,t,mode)
rng=random.Random(94);cases=[]
for i in range(80):
 w,h=rng.randrange(1,10),rng.randrange(1,10)
 g=[[rng.choice([None,0,1,2,20])for _ in range(w)]for _ in range(h)]
 s,t=rng.randrange(w*h),rng.randrange(w*h);g[s//w][s%w]=0;g[t//w][t%w]=0;cases.append([g,s,t])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([g,s,t])=>['astar','dijkstra'].map(k=>M.solve(g,s,t,k)))))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (g,s,t),r in zip(cases,o):
 for mode,z in zip((True,False),r):check(g,s,t,z);assert z==trace(g,s,t,mode)
print(len(rows),'raw grids x two algorithms optimum via heapq, exact path/expansion trace; 80 rectangular/zero/no-path/start=goal independent cases')
