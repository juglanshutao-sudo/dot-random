import sys,json,subprocess,itertools
from pathlib import Path
from functools import lru_cache
p=Path(sys.argv[1])
def winner(b,n,t):
 # graph reachability using set closure; axial adjacency dx+dy in {-1,0,1}.
 active={(i%n,i//n)for i,v in enumerate(b) if v==t}
 seen={z for z in active if z[0 if t==1 else 1]==0}
 while True:
  new=seen|{q for q in active if any(max(abs(q[0]-z[0]),abs(q[1]-z[1]),abs((q[0]-z[0])+(q[1]-z[1])))==1 for z in seen)}
  if new==seen:break
  seen=new
 return any(z[0 if t==1 else 1]==n-1 for z in seen)
@lru_cache(None)
def winning(b,t):
 if winner(b,3,t):return True
 if winner(b,3,3-t):return False
 return any(not winning(b[:i]+(t,)+b[i+1:],3-t) for i,v in enumerate(b) if not v)
allb=list(itertools.product(range(3),repeat=9));(p/'a-inputs.json').write_text(json.dumps(allb))
author=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(require('./a-inputs.json').map(b=>[M.winner(b,3,1),M.winner(b,3,2)])));"],cwd=p))
for a,b in zip(author,allb):
 assert a==[winner(b,3,1),winner(b,3,2)] and not all(a)
 if all(b):assert any(a)
seen=set()
def visit(b,t):
 if (b,t) in seen:return
 seen.add((b,t))
 if winner(b,3,1) or winner(b,3,2):return
 for i,v in enumerate(b):
  if not v:visit(b[:i]+(t,)+b[i+1:],3-t)
visit((0,)*9,1)
states=[(b,t) for b,t in sorted(seen)]
(p/'a-states.json').write_text(json.dumps(states))
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(require('./a-states.json').map(([b,t])=>[M.win(b,t),M.best(b,t)])));"],cwd=p))
for (b,t),(w,h) in zip(states,data):
 v=winning(b,t);assert w==v
 if winner(b,3,1)or winner(b,3,2):assert h is None
 else:
  choices=[i for i,x in enumerate(b) if not x];good=[i for i in choices if not winning(b[:i]+(t,)+b[i+1:],3-t)]
  assert h==(good or choices)[0]
paths=[];b=(0,)*9;t=1
while not winner(b,3,1) and not winner(b,3,2):
 choices=[i for i,x in enumerate(b) if not x];good=[i for i in choices if not winning(b[:i]+(t,)+b[i+1:],3-t)]
 i=(good or choices)[0];paths.append((t,i,winning(b,t)));b=b[:i]+(t,)+b[i+1:];t=3-t
(p/'a-path.json').write_text(json.dumps(paths))
print(len(allb),'all board connections; reachable',len(states),'minimax winning/hint states; actual optimal path',paths,'PASS')
