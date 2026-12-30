import json,sys,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]);d=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify({e:M.edges,l:[0,1,2,3].map(i=>M.level(i)),s:[0,1,2,3].map(i=>M.solve(M.level(i))[0])}))"],cwd=p))
all=[]
for rows in itertools.product(itertools.permutations(range(1,5)),repeat=4):
 if any(len(set(col))!=4 for col in zip(*rows)):continue
 if any(len({rows[y+dy][x+dx] for dy in [0,1] for dx in [0,1]})!=4 for y in [0,2] for x in [0,2]):continue
 all.append(sum((list(r) for r in rows),[]))
assert len(all)==288
def clue(a,b):return int(abs(a-b)==1)+2*int(max(a,b)==2*min(a,b))
for l,s in zip(d['l'],d['s']):
 ans=[x for x in all if [clue(x[a],x[b]) for a,b in d['e']]==l['dots']]
 assert ans==[s]
(p/'a-solutions.json').write_text(json.dumps(d['s']));print('24^4 row arrays, 288 Sudoku; four full clue signatures each unique PASS')
