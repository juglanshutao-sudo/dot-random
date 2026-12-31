import sys,hashlib,json,itertools,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=json.loads((p/'levels.json').read_text());fn=runpy.run_path(str(Path(__file__).with_name('game-oracles.py')))['sukoro']
coords=list(itertools.product(range(4),repeat=2))
for l in L:
 clues={divmod(i,4):v for i,v in l['clues']};free=sorted(set(coords)-set(clues));solutions=[]
 for mask in range(1<<len(free)):
  cells=set(clues)|{c for j,c in enumerate(free) if mask>>j&1}
  val={c:sum(abs(c[0]-q[0])+abs(c[1]-q[1])==1 for q in cells) for c in cells}
  if fn(4,val,clues):solutions.append([val.get(c,0) for c in coords])
 assert solutions==[l['solution']],solutions
 print('one solution from',2**len(free),'occupancy subsets')
