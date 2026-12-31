from common import *
import itertools
adj={i:{j for j in range(16) if abs(i%4-j%4)+abs(i//4-j//4)==1} for i in range(16)}
edges=[(i,j) for i in range(16) for j in adj[i] if i<j]
def allowed(l,W):
 c=Counter(l['g'][i] for i in W)
 return all(c[r]>0 and (not v or c[r]==v) for r,v in enumerate(l['c'])) and not any(i not in W and j not in W and l['g'][i]!=l['g'][j] for i,j in edges)
from collections import Counter
def valid(l,e):
 if len(e)<4:return False
 es=[tuple(sorted(q)) for q in e]
 if len(set(es))!=len(es) or any(q not in edges for q in es):return False
 W={i for q in es for i in q}
 if not allowed(l,W) or any(sum(i in q for q in es)!=2 for i in W):return False
 for r in range(len(l['c'])):
  if sum((l['g'][i]==r)!=(l['g'][j]==r) for i,j in es)!=2:return False
 seen={min(W)}
 while True:
  new=seen|{j for i,j in es if i in seen}|{i for i,j in es if j in seen}
  if new==seen:return seen==W
  seen=new
# enumerate edge assignments using local degree constraints, selecting most constrained unfinished vertex
def loops(W):
 avail={q for q in edges if set(q)<=W};out=[]
 def rec(remaining,selected,d):
  if any(v>2 for v in d.values()):return
  choice={i:[e for e in remaining if i in e] for i in W}
  if any(len(choice[i])<2-d[i] for i in W):return
  if all(v==2 for v in d.values()):out.append(sorted(selected));return
  i=min((i for i in W if d[i]<2),key=lambda i:len(choice[i])-2+d[i])
  for q in itertools.combinations(choice[i],2-d[i]):
   e=d.copy()
   for a,b in q:e[a]+=1;e[b]+=1
   rec(remaining-set(choice[i]),selected|set(q),e)
 rec(avail,set(),{i:0 for i in W});return out
def solve(l):
 out=[];count=0
 for mask in range(65536):
  W={i for i in range(16) if mask>>i&1}
  if len(W)<4 or len(W)%2 or not allowed(l,W) or any(len(adj[i]&W)<2 for i in W):continue
  for e in loops(W):
   count+=1
   if valid(l,e):out.append([list(q) for q in e])
 return out,count
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='0bacc2140b17170e27aaacdd61c529ca6cdb2c31c44b5af84caca05d24619fc9';levs=json.loads((p/'levels.json').read_text());assert len(levs)==4
 count=0;cases=[];rng=random.Random(629)
 for l in levs:
  sol,n=solve(l);assert sol==[l['edges']];count+=n
  assert candidate(p,'console.log(JSON.stringify(require("./core").solve('+json.dumps(l)+')))')==sol
  for _ in range(300):
   e=[q.copy() for q in l['edges']]
   if rng.randrange(2):e.pop(rng.randrange(len(e)))
   if rng.randrange(2):e.append(rng.sample(range(16),2))
   cases.append([l,e])
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([l,e])=>M.valid(l,e))))');assert got==[valid(l,e) for l,e in cases]
 print('PASS four 65536-mask loops unique by degree-2 constraints',count,'candidate two-regular graphs,',len(cases),'validator mutations')
