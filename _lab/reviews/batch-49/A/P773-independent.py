import sys,json,hashlib,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=runpy.run_path(str(Path(__file__).with_name('game-oracles.py')))['nawabari'];D=json.loads((p/'levels.json').read_text())
for d in D:
 clues={divmod(i,4):k for i,k in d['clues']}
 sols=L(4,4,clues);expected=sorted((r,R,c,C) for r,c,R,C in d['solution'])
 assert len(sols)==1 and sorted(sols[0])==expected,(sols,expected)
 print('unique exact-cover partition',len(expected),'rectangles')
