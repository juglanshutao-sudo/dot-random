import sys,json,subprocess,collections
from pathlib import Path
p=Path(sys.argv[1]).resolve();js="const M=require('./core');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let p=M.level(i);return [p,M.shortest(p.board,p.n,p.colors)]})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));out=[]
def solve(n,colors,a):
 N=n*n;adj=[{j for j in range(N) if abs(i//n-j//n)+abs(i%n-j%n)==1} for i in range(N)]
 def closure(mask,c):
  area=set(mask)
  while True:
   nxt=area|{j for i in area for j in adj[i] if a[j]==c}
   if nxt==area:return frozenset(area)
   area=nxt
 start=closure({0},a[0]);q=collections.deque([(start,[])]);seen={start}
 while q:
  mask,path=q.popleft()
  if len(mask)==N:return path
  for c in range(colors):
   z=closure(mask,c)
   if z not in seen:seen.add(z);q.append((z,path+[c]))
 raise AssertionError('no solve')
for P,author in data:
 n=P['n'];a=P['board'];c=P['colors'];path=solve(n,c,a)
 assert len(path)==len(author);out.append(dict(n=n,colors=c,board=a,path=path));print(n,'minimum',len(path),'component-bitmask BFS independent')
# Independent exhaustive small states. 
cases=[[list(a),2,3] for a in __import__('itertools').product(range(3),repeat=4)]
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.shortest(...a))))"
extra=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for (a,n,c),r in zip(cases,extra):assert len(r)==len(solve(n,c,a))
print('81 exhaustive 2x2 three-color boards')
print(json.dumps(out))
