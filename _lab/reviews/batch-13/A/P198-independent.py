import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]).resolve()
js="const M=require('./core.js');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let p=M.level(i);return [p,M.solve(p)]})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));out=[]
for P,sol in data:
 n=P['n'];g=P['givens'];allcells=set(range(n*n));nb=[{j for j in allcells if abs(i//n-j//n)+abs(i%n-j%n)==1} for i in allcells];rows=[[] for _ in g]
 # Build connected components as exact-cover candidates, enumerating only cells matching region size or blank.
 for k in range(1,len(g)+1):
  allowed=[i for i,v in enumerate(g) if not v or v==k]
  if len(allowed)<k:continue
  for ss in itertools.combinations(allowed,k):
   s=set(ss);border=set.union(*(nb[i] for i in s))-s
   if any(g[i]==k for i in border):continue
   reached={ss[0]}
   while True:
    v=reached|(set.union(*(nb[i] for i in reached))&s)
    if v==reached:break
    reached=v
   if reached!=s:continue
   for i in s:rows[i].append((k,s,border))
 ans=[]
 def solve(rem,placed):
  if not rem:
   v=[0]*len(g)
   for k,s,border in placed:
    for i in s:v[i]=k
   ans.append(v);return
  opts=min(([r for r in rows[i] if r[1]<=rem and all(k!=r[0] or not (r[2]&s) for k,s,_ in placed)] for i in rem),key=len)
  for k,s,border in opts:solve(rem-s,placed+[(k,s,border)])
 solve(allcells,[])
 assert len(ans)==1 and ans==sol
 out.append(dict(n=n,givens=g,solution=ans[0]));print(n,'unique connected-region exact-cover with equal-size border exclusion, candidates',sum(len(x) for x in rows))
print(json.dumps(out))
