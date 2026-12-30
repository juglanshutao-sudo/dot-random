import sys,json,subprocess,random
from pathlib import Path
p=Path(sys.argv[1]);cases=[]
for n in [2,3,4]:
 for seed in range(12):
  edges=[(a,b)for a in range(2*n+1)for b in range(2*n+1)if (a+b)%2==1];rng=random.Random(seed);rng.shuffle(edges)
  turn=1;E={};B={};trace=[]
  for a,b in edges:
   E[f'{a},{b}']=turn;made=[]
   # this new edge only touches up to 2 adjacent boxes.
   for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
    r,c=a+dr,b+dc
    if not(1<=r<2*n and 1<=c<2*n and r%2 and c%2):continue
    key=f'{r},{c}'
    if key not in B and all(f'{r+u},{c+v}'in E for u,v in [(1,0),(-1,0),(0,1),(0,-1)]):
     B[key]=turn;made.append(key)
   if not made:turn=3-turn
   trace.append(dict(edge=[a,b],turn=turn,edges=E.copy(),boxes=B.copy(),made=len(made)))
  cases.append(dict(n=n,edges=edges,trace=trace))
(p/'a-games.json').write_text(json.dumps(cases))
actual=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(require('./a-games.json').map(z=>{let g=M.start(z.n);return z.edges.map(([a,b])=>{g=M.move(g,a,b);return {turn:g.turn,edges:g.edges,boxes:g.boxes}})})));"],cwd=p))
for c,trace in zip(cases,actual):
 for a,b in zip(c['trace'],trace):assert {k:a[k]for k in ['turn','edges','boxes']}==b
assert any(z['made']==2 for c in cases for z in c['trace'])
selected=[next(c for c in cases if c['n']==n and any(z['made']==2 for z in c['trace'])) for n in [2,3,4]]
(p/'a-paths.json').write_text(json.dumps(selected));print(len(cases),'complete games',sum(len(c['trace'])for c in cases),'actual move states; double claims',sum(z['made']==2 for c in cases for z in c['trace']),'PASS')
