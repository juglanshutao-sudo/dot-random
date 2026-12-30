import sys,json,subprocess,itertools,collections
from pathlib import Path
p=Path(sys.argv[1]);js="const M=require('./core');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let s=M.level(i);return [s,M.moves(s),M.solve(s)]})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True))
triples=[]
for y in range(5):
 for x in range(5):
  for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
   if 0<=x+2*dx<5 and 0<=y+2*dy<5:triples.append((5*y+x,5*(y+dy)+x+dx,5*(y+2*dy)+x+2*dx))
def legal(s):return [(a,b,c) for a,b,c in triples if a in s and b in s and c not in s]
def solve(s):
 queue=collections.deque([(s,[])]);seen={s}
 while queue:
  s,path=queue.popleft()
  if len(s)==1:return path
  for a,b,c in legal(s):
   n=(s-{a,b})|{c}
   if n not in seen:seen.add(n);queue.append((n,path+[(a,b,c)]))
 return None
out=[]
for mask,a,path in data:
 s=frozenset(i for i in range(25) if mask>>i&1);own=solve(s);assert own is not None and len(own)==len(s)-1==len(path)
 assert sorted(legal(s))==sorted(map(tuple,a))
 t=s
 for a,b,c in path:
  assert (a,b,c) in legal(t);t=(t-{a,b})|{c}
 assert len(t)==1
 out.append(dict(s=sorted(s),path=own));print(len(s),'pegs, independent BFS reaches one in',len(own),'moves')
print(json.dumps(out))
