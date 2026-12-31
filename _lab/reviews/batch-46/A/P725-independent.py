import sys,hashlib,json,itertools,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=json.loads((p/'levels.json').read_text());fn=runpy.run_path(str(Path(__file__).with_name('oracle-lib.py')))['canal_legal']
for l in L:
 clues={divmod(i,4):v for i,v in l['clues']};solutions=[];cells=sorted(set(itertools.product(range(4),repeat=2))-set(clues))
 for mask in range(1<<len(cells)):
  dark={c for k,c in enumerate(cells) if (mask>>k)&1}
  if fn(4,clues,dark):solutions.append(sorted(r*4+c for r,c in dark))
 assert solutions==[sorted(l['solution'])],solutions
 print('unique among',2**len(cells),'possible nonclue masks',solutions)
