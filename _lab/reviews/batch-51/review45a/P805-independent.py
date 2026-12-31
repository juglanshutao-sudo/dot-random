import sys,hashlib,json,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=runpy.run_path(str(Path(__file__).with_name('puzzle-oracles.py')))['galaxies'];D=json.loads((p/'levels.json').read_text())
for d in D:
 sols=L(4,4,[(y,x) for x,y in d['centers']])
 expected={i:sum(1<<v for v in g) for i,g in enumerate(d['solution'])}
 assert sols==[expected],sols
 print('one independent connected symmetric exact-cover partition,',len(d['centers']),'centers')
