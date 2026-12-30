import json,sys,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]);data=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify([0,1,2,3].map(i=>({l:M.level(i),s:M.solve(M.level(i))[0]}))));"],cwd=p))
for z in data:
 l=z['l'];r=l['rooms'];giv=l['givens'];groups=[[i for i,k in enumerate(r)if k==j]for j in sorted(set(r))];opts=[]
 for G in groups:
  seen={G[0]};todo=list(seen)
  while todo:
   i=todo.pop()
   for j in G:
    if j not in seen and abs(i%4-j%4)+abs(i//4-j//4)==1:seen.add(j);todo.append(j)
  assert len(seen)==len(G)
  opts.append([x for x in itertools.permutations(range(1,len(G)+1))if all(giv[i]in [0,v]for i,v in zip(G,x))])
 ans=[]
 for o in itertools.product(*opts):
  s=[0]*16
  for G,seq in zip(groups,o):
   for i,v in zip(G,seq):s[i]=v
  if all(s[i]!=s[j] or max(abs(i%4-j%4),abs(i//4-j//4))!=1 for i in range(16)for j in range(i)):ans.append(s)
 assert ans==[z['s']]
(p/'a-solutions.json').write_text(json.dumps(data));print('four exact unique contiguous region constraints independent full room permutations PASS')
