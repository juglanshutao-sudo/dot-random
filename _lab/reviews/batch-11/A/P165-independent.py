import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>{let p=m.generate(...l);return {p,s:m.solve(p)}})))"
rows=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
for row in rows:
 pz=row['p'];n=pz['n'];g=pz['given'];lt=pz['lt'];opts=[]
 for y in range(n):
  a=[]
  for v in itertools.permutations(range(1,n+1)):
   if any(g[y*n+x] and g[y*n+x]!=v[x] for x in range(n)):continue
   if any(i//n==y and j//n==y and v[i%n]>=v[j%n] for i,j in lt):continue
   a.append(v)
  opts.append(a)
 sols=[]
 def rec(y,path):
  if y==n:sols.append(sum([list(v) for v in path],[]));return
  for a in opts[y]:
   if any(a[x] in [r[x] for r in path] for x in range(n)):continue
   new=path+[a]
   if any(i//n<=y and j//n<=y and new[i//n][i%n]>=new[j//n][j%n] for i,j in lt):continue
   rec(y+1,new)
 rec(0,[])
 assert sols==row['s'] and len(sols)==1
 print(n,'givens',sum(bool(x) for x in g),'inequalities',len(lt),'independent row candidates',list(map(len,opts)),'unique Latin solution')
