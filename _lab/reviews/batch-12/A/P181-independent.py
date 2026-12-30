import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]).resolve()
js="const M=require('./core.js');console.log(JSON.stringify([0,1,2,3].map(i=>{let p=M.level(i);return {p,solutions:M.solve(p)}})))"
levels=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True))
results=[]
for level in levels:
 p0=level['p'];n=p0['n'];cl=p0['clues'];matrix=[[] for _ in range(n*n+len(cl))]
 for x1,y1,x2,y2 in itertools.product(range(n),repeat=4):
  if x2<x1 or y2<y1:continue
  area=(x2-x1+1)*(y2-y1+1);c=[i for i,(x,y,v) in enumerate(cl) if x1<=x<=x2 and y1<=y<=y2]
  if len(c)!=1 or cl[c[0]][2]!=area:continue
  cols=set(y*n+x for x in range(x1,x2+1) for y in range(y1,y2+1))|{n*n+c[0]}
  item=((x1,y1,x2,y2),cols)
  for k in cols:matrix[k].append(item)
 answers=[]
 def dfs(colset,rows):
  if not colset:answers.append(rows);return
  choices=min(([r for r in matrix[k] if r[1]<=colset] for k in colset),key=len)
  for r,c in choices:dfs(colset-c,rows+[r])
 dfs(set(range(len(matrix))),[])
 assert len(answers)==1 and len(level['solutions'])==1
 assert sorted(answers[0])==sorted(map(tuple,level['solutions'][0]))
 results.append({'n':n,'solution':answers[0]});print(n,'unique exact-cover, candidate rows',sum(len(x) for x in matrix[n*n:]))
print(json.dumps(results))
