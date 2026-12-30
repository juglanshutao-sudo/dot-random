import sys,json,subprocess,itertools,math
from pathlib import Path
p=Path(sys.argv[1]).resolve()
js="const M=require('./core.js');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let p=M.level(i);return [p,M.solve(p)]})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True))
out=[]
for P,sol in data:
 n=P['n'];cages=P['cages'];ans=[];perms=list(itertools.permutations(range(1,n+1)));assert sorted(i for c in cages for i in c['cells'])==list(range(n*n))
 def ok(vals):
  for c in cages:
   a=[vals[i] for i in c['cells'] if i<len(vals)];full=len(a)==len(c['cells']);op,t=c['op'],c['target']
   if not a:continue
   if op=='+' and (sum(a)>t or full and sum(a)!=t):return False
   if op=='×' and (t%math.prod(a)!=0 or full and math.prod(a)!=t):return False
   if op=='=' and a[0]!=t:return False
   if full and op=='-' and abs(a[0]-a[1])!=t:return False
   if full and op=='/' and max(a)!=t*min(a):return False
  return True
 def visit(vals,cols):
  if len(vals)==n*n:ans.append(vals);return
  for row in perms:
   if any(row[j] in cols[j] for j in range(n)):continue
   nv=vals+list(row)
   if ok(nv):visit(nv,[cols[j]|{row[j]} for j in range(n)])
 visit([], [set() for _ in range(n)]);assert len(ans)==1 and ans==sol
 out.append(dict(n=n,solution=ans[0]));print(n,'independent row-permutation search and full cage arithmetic unique')
print(json.dumps(out))
