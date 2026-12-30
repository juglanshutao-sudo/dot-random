import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1])
js="const m=require(process.argv[1]);console.log(JSON.stringify(m.maps.map(rows=>{let g=m.graph(rows);return {rows,names:g.names,edges:g.edges,k:m.minimum(g),connected:m.connected(rows),color:m.solve(g,m.minimum(g))}})))"
rows=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
for data in rows:
 grid=data['rows'];H=len(grid);W=len(grid[0]);names=sorted(set(''.join(grid)));E=set()
 for y in range(H):
  for x in range(W):
   for u,v in [(x+1,y),(x,y+1)]:
    if u<W and v<H and grid[y][x]!=grid[v][u]:E.add(tuple(sorted([grid[y][x],grid[v][u]])))
 assert E==set(tuple(sorted(e)) for e in data['edges'])
 for name in names:
  cells={(x,y) for y in range(H) for x in range(W) if grid[y][x]==name};visited={next(iter(cells))};front=list(visited)
  while front:
   x,y=front.pop()
   for pt in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
    if pt in cells and pt not in visited:visited.add(pt);front.append(pt)
  assert visited==cells
 k=1
 while True:
  sols=[]
  for a in itertools.product(range(k),repeat=len(names)):
   c=dict(zip(names,a))
   if all(c[a]!=c[b] for a,b in E):sols.append(c)
  if sols:break
  k+=1
 assert k==data['k'] and data['color'] in sols
 print(len(names),'regions',len(E),'adjacencies, min colors',k,'valid colorings',len(sols))
