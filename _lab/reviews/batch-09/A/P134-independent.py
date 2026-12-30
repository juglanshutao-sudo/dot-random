import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>{let p=m.generate(...l);return {p,s:m.solve(p)}})))"
rows=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
for row in rows:
 pz=row['p'];w,h=pz['w'],pz['h'];cells=set(range(w*h));clues={x['i']:x['n'] for x in pz['clues']}
 adj={i:{j for j in cells if abs(i%w-j%w)+abs(i//w-j//w)==1} for i in cells}
 def conn(c):
  if not c:return False
  a={next(iter(c))};q=list(a)
  while q:
   i=q.pop()
   for j in (adj[i]&c)-a:a.add(j);q.append(j)
  return a==c
 def island_candidates(i,n):
  others=set(clues)-{i};ban=others|set().union(*(adj[j] for j in others))
  allowed=cells-ban-{i}
  return [set(c)|{i} for c in itertools.combinations(allowed,n-1) if conn(set(c)|{i})]
 opts=[island_candidates(i,n) for i,n in clues.items()]
 sols=[]
 def rec(i,land):
  if i==len(opts):
   sea=cells-land
   if not conn(sea):return
   if any({y*w+x,y*w+x+1,(y+1)*w+x,(y+1)*w+x+1}<=sea for y in range(h-1) for x in range(w-1)):return
   sols.append([2 if j in land else 1 for j in range(w*h)]);return
  forbidden=land|set().union(*(adj[j] for j in land))
  for island in opts[i]:
   if not island&forbidden:rec(i+1,land|island)
 rec(0,set())
 assert len(sols)==1 and sols==row['s']
 print(w,h,'clues',len(clues),'independent subset candidates',list(map(len,opts)),'unique solution')
