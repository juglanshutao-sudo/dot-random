import sys,json,subprocess
from pathlib import Path
from functools import lru_cache
p=Path(sys.argv[1])
# independently derive board via coordinate sets, and classify game by recursive losing children.
def legal(s,t):
 return [(a,a+(4 if t=='V' else 1)) for a in range(16) if (a//4<3 if t=='V' else a%4<3) and a not in s and a+(4 if t=='V' else 1) not in s]
@lru_cache(None)
def winning(s,t):
 return any(not winning(s|frozenset(move),'H' if t=='V' else 'V') for move in legal(s,t))
data=json.loads(subprocess.check_output(['node','-e',"""const m=require('./core');let rows=[];for(let s=0;s<65536;s++)for(let t of ['V','H'])rows.push([m.moves(s,t),m.win(s,t),m.hint(s,t)]);console.log(JSON.stringify({rows,levels:[0,1,2,3].map(i=>m.level(i))}));"""],cwd=p))
for i,(a,win,h) in enumerate(data['rows']):
 s=frozenset(j for j in range(16) if i//2&(1<<j));t=['V','H'][i%2]
 m=legal(s,t);assert a==[x[0] for x in m] and win==winning(s,t)
 good=[x[0] for x in m if not winning(s|frozenset(x),'H' if t=='V' else 'V')]
 assert h==(good or [x[0] for x in m] or [None])[0]
print(len(data['rows']),'all masks and turns, legal moves and minimax/Hints exhaustive PASS')
(p/'a-levels.json').write_text(json.dumps(data['levels']))
