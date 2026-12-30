from pathlib import Path
import itertools,sys,json,subprocess
p=Path(sys.argv[1]).resolve()
def levels():
 return json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify(require(process.argv[1]).levels))',str(p/'core.js')],text=True))
def independent(g):
 n=len(g);allowed=[r for r in itertools.product((0,1),repeat=n) if sum(r)==n//2 and '000' not in ''.join(map(str,r)) and '111' not in ''.join(map(str,r))]
 opts=[[r for r in allowed if all(v<0 or r[i]==v for i,v in enumerate(row))] for row in g]
 colopts=[[r for r in allowed if all(row[c]<0 or r[i]==row[c] for i,row in enumerate(g))] for c in range(n)]
 prefix=[[{r[:k] for r in opts} for k in range(n+1)] for opts in colopts]
 sols=[]
 def dfs(rows):
  k=len(rows)
  if k==n:
   cols=list(zip(*rows))
   if len(set(cols))==n:sols.append(rows[:])
   return
  for r in opts[k]:
   if r in rows:continue
   new=rows+[r]
   if all(tuple(a[c] for a in new) in prefix[c][k+1] for c in range(n)):
    dfs(new)
 dfs([])
 return sols
if __name__=='__main__':
 for l in levels():
  g=l['g'];ret=independent(g)
  assert len(ret)==1,(l['name'],len(ret))
  sol=ret[0]
  assert len(set(sol))==len(g) and len(set(zip(*sol)))==len(g)
  print(l['name'],len(g),'x',len(g),'unique solution; clues',sum(v>=0 for row in g for v in row))
