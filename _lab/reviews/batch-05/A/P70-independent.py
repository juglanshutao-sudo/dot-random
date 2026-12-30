import sys,json,subprocess,random
from pathlib import Path
from collections import deque
p=Path(sys.argv[1]);r=random.Random(199)
def neighbors(n,i):return [j for j in range(n*n) if j!=i and max(abs(i%n-j%n),abs(i//n-j//n))==1]
def make(n,m,s,first):
 pool=[j for j in range(n*n) if j!=first and j not in neighbors(n,first)]
 for j in range(len(pool)-1,0,-1):
  s=(1664525*s+1013904223)%2**32;k=s%(j+1);pool[j],pool[k]=pool[k],pool[j]
 mines=set(pool[:m]);return [-1 if j in mines else len(set(neighbors(n,j))&mines) for j in range(n*n)]
def reveal(board,state,n,i):
 state=state[:];q=deque([i]);lost=False
 while q:
  j=q.popleft()
  if state[j]:continue
  state[j]=1
  if board[j]<0:lost=True;break
  if not board[j]:q.extend(neighbors(n,j))
 return dict(state=state,lost=lost,won=not lost and all(board[i]==-1 or v==1 for i,v in enumerate(state)))
cases=[]
for n,m in [(6,5),(9,10),(12,23)]:
 for s in [0,1,2**32-1]+[r.randrange(2**32) for _ in range(15)]:
  for i in [0,n//2*n+n//2,n*n-1]:
   b=make(n,m,s,i);state=[0]*(n*n)
   for j in range(n*n):
    if b[j]==-1 and r.random()<.3:state[j]=2
   cases.append([n,m,s,i,state])
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([n,k,s,i,state])=>{let board=m.make(n,k,s,i),res=m.reveal(board,state,n,i);return {board,res,hint:m.hint(board,res.state,n)}})))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps(cases).encode()))
for (n,m,s,i,state),o in zip(cases,out):
 b=make(n,m,s,i);assert o['board']==b and b[i]==0 and b.count(-1)==m
 ref=reveal(b,state,n,i);assert ref==o['res']
 h=o['hint'];state=ref['state']
 if h:
  assert state[h['clue']]==1 and all(state[j]==0 and j in neighbors(n,h['clue']) for j in h['targets'])
  assert all((b[j]!=-1 if h['mode']=='open' else b[j]==-1) for j in h['targets'])
print(len(cases),'first clicks, exact mine generation/flood opening and safe local hints when flags correct')
