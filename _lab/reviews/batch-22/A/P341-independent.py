import json,sys,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]);d=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify([0,1,2,3].map(i=>({l:M.level(i),s:M.solve(M.level(i))[0]}))));"],cwd=p))
def check(x,y,v):return x%4!=y%4 and x//4!=y//4 or abs(x%4-y%4)+abs(x//4-y//4)>v
for z in d:
 l=z['l'];r=l['rooms'];giv=l['givens'];groups=[[i for i,k in enumerate(r) if k==j] for j in sorted(set(r))]
 choices=[]
 for group in groups:
  seen={group[0]};todo=list(seen)
  while todo:
   i=todo.pop()
   for j in group:
    if j not in seen and abs(i%4-j%4)+abs(i//4-j//4)==1:seen.add(j);todo.append(j)
  assert len(seen)==len(group)
  choices.append([x for x in itertools.permutations(range(1,len(group)+1)) if all(giv[i] in [0,v] for i,v in zip(group,x))])
 ans=[]
 for item in itertools.product(*choices):
  s=[0]*16
  for G,values in zip(groups,item):
   for i,v in zip(G,values):s[i]=v
  if all(s[i]!=s[j] or check(i,j,s[i]) for i in range(16) for j in range(i)):ans.append(s)
 assert ans==[z['s']]
(p/'a-solutions.json').write_text(json.dumps(d));print('four independent connected rooms, all room permutations exact unique PASS')
