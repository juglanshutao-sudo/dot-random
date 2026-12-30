from itertools import product
from collections import deque
from pathlib import Path
import subprocess,json,hashlib,sys
root=Path(sys.argv[1]).resolve()
def load(d,var):
  f=root/d; raw=subprocess.check_output(['node','-e',f'console.log(JSON.stringify(require("./core.js").{var}))'],cwd=f)
  print(d,'SHA256',hashlib.sha256((f/'index.html').read_bytes()).hexdigest())
  return json.loads(raw)
def runlen(seq):
 return tuple(map(len,[part for part in ''.join(map(str,seq)).split('0') if part]))
for puzzle in load('p37-nonogram','puzzles'):
 bits=puzzle['bits'];n=len(bits)
 rclue=[runlen(row) for row in bits];cclue=[runlen(col) for col in zip(*bits)]
 all_rows=list(product([0,1],repeat=n))
 rows=[[row for row in all_rows if runlen(row)==r] for r in rclue]
 # Independent verifier accepts a partial column only if its closed runs match exact clue prefix
 # and final open run is not longer than next clue. Count all solutions (not limited to 2).
 solved=[]
 def rec(mat):
  if len(mat)==n:
   if [runlen(c) for c in zip(*mat)]==cclue:solved.append(mat)
   return
  for row in rows[len(mat)]:
   nextmat=mat+[row];valid=True
   for clue,col in zip(cclue,zip(*nextmat)):
    closed=runlen(col)
    if col[-1]==1:
     if not len(closed)<=len(clue) or closed[:-1]!=clue[:len(closed)-1] or closed[-1]>clue[len(closed)-1]:valid=False;break
    elif closed!=clue[:len(closed)]:valid=False;break
    # pruning minimum remaining run length optional
   if valid:rec(nextmat)
 rec([])
 print(puzzle['title'],'all solutions independently counted:',len(solved))
 assert len(solved)==1 and [''.join(map(str,row)) for row in solved[0]]==bits

lens=[]
for m in load('p38-tilt-vault','maps'):
 n=len(m); start=next((r,c) for r in range(n) for c in range(n) if m[r][c]=='S')
 # Independent BFS computes trajectories row/column slicing until boundary/obstacle; explicit collected frozenset.
 def successors(state):
  r,c,collected=state
  rays=[[(rr,c) for rr in range(r-1,-1,-1)],[(r,cc) for cc in range(c+1,n)],[(rr,c) for rr in range(r+1,n)],[(r,cc) for cc in range(c-1,-1,-1)]]
  for ray in rays:
   path=[]
   for rr,cc in ray:
    if m[rr][cc]=='#':break
    path.append((rr,cc))
   if path:
    rr,cc=path[-1];labels=frozenset(m[i][j] for i,j in path if m[i][j] in 'AB')
    yield(rr,cc,collected|labels)
 init=(*start,frozenset());q=deque([(init,0)]);seen={init};best=None
 while q:
  s,d=q.popleft()
  if len(s[2])==2 and m[s[0]][s[1]]=='E':
   if best is None:best=d
  for t in successors(s):
   if t not in seen:seen.add(t);q.append((t,d+1))
 print('map',len(lens)+1,'shortest',best,'reachable states',len(seen))
 lens.append(best)
assert lens==[5,6,9,11,14,16]
print('P37 complete uniqueness and P38 independent exhaustive BFS PASS')
