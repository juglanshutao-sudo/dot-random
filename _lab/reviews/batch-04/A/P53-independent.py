from pathlib import Path
from collections import deque
import sys,json,subprocess
p=Path(sys.argv[1]).resolve()
def adjacent(a,n):
 z=a.index(0);i,j=divmod(z,n)
 for di,dj in [(-1,0),(1,0),(0,-1),(0,1)]:
  x,y=i+di,j+dj
  if 0<=x<n and 0<=y<n: yield x*n+y
def move(a,i,n):
 if i not in adjacent(a,n):raise ValueError("nonadjacent")
 a=list(a);z=a.index(0);a[i],a[z]=a[z],a[i]
 return tuple(a)
def goal(n):return tuple(range(1,n*n))+(0,)
def solvable(a,n):
 # Every move flips complete permutation sign and blank checkerboard. Goal has known invariant.
 ranks={v:i for i,v in enumerate(goal(n))};s=[ranks[v] for v in a]
 sign=sum(x>y for i,x in enumerate(s) for y in s[i+1:])%2
 i,j=divmod(a.index(0),n)
 return (sign+i+j)%2==0
js="const M=require(process.argv[1]);console.log(JSON.stringify([3,4,5].flatMap(n=>Array.from({length:40},(_,seed)=>{let a=M.shuffle(n,({3:12,4:28,5:54})[n],seed);let b=[...a.board];let k=b.findIndex(x=>x>0),j=b.findIndex((x,i)=>x>0&&i!==k);[b[k],b[j]]=[b[j],b[k]];return {n,...a,s:M.parity(a.board,n),swapped:M.parity(b,n),swap:b}}))));"
cases=json.loads(subprocess.check_output(['node','-e',js,str(p/'core.js')],text=True))
dist={goal(3):0};q=deque(dist)
while q:
 a=q.popleft()
 for i in adjacent(a,3):
  b=move(a,i,3)
  if b not in dist:dist[b]=dist[a]+1;q.append(b)
assert len(dist)==181440
for r in cases:
 a=tuple(r['board']);n=r['n']
 assert solvable(a,n) and r['s']['solvable']
 assert not solvable(r['swap'],n) and not r['swapped']['solvable']
 for i in r['reverse']:a=move(a,i,n)
 assert a==goal(n)
three=[r['board'] for r in cases if r['n']==3][:10]+[[8,6,7,2,5,4,3,0,1]]
js2="const M=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(a=>M.shortest3(a))));"
routes=json.loads(subprocess.check_output(['node','-e',js2,str(p/'core.js'),json.dumps(three)],text=True))
for a,r in zip(three,routes):
 assert len(r)==dist[tuple(a)]
 for i in r:a=move(a,i,3)
 assert a==goal(3)
print('Independent complete permutation parity + reverse replay:',len(cases),'boards all reachable and opposite-parity swapped unreachable; independent complete 181440-state 3x3 BFS verified 11 shortest paths, hardest length',len(routes[-1]))
