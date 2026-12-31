import sys,hashlib,json,itertools,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=runpy.run_path(str(Path(__file__).with_name('game-oracles.py')))['tasquare']
D=json.loads((p/'levels.json').read_text());total=0
for d in D:
 clues={divmod(i,4):v for i,v in d['clues']};free=sorted(set(itertools.product(range(4),repeat=2))-set(clues));sols=[]
 for mask in range(1<<len(free)):
  dark={v for k,v in enumerate(free) if mask>>k&1};total+=1
  if L(4,dark,clues):sols.append(sorted(r*4+c for r,c in dark))
 assert sols==[d['solution']],sols
print(len(D),'independent unique solutions across',total,'forced-white masks, black square components, white connectivity, distinct adjacent areas and ?')
