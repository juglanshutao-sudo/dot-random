import sys,json,subprocess,math
from pathlib import Path
p=Path(sys.argv[1]);rows=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');let r=[];for(let a=0;a<=20;a++)for(let b=0;b<=20;b++)r.push({a,b,m:M.moves(a,b),w:M.win(a,b),h:M.hint(a,b)});console.log(JSON.stringify(r));"],cwd=p))
phi=(1+math.sqrt(5))/2;P={(math.floor(i*phi),math.floor(i*phi*phi)) for i in range(21)}
P|={(b,a) for a,b in P}
for r in rows:
 a,b=r['a'],r['b'];moves=[(x,y) for x in range(a+1) for y in range(b+1) if (x,y)!=(a,b) and (x==a or y==b or a-x==b-y)]
 assert set(map(tuple,r['m']))==set(moves) and r['w']==((a,b) not in P)
 if moves:
  assert tuple(r['h']) in moves and (not r['w'] or tuple(r['h']) in P)
 else:assert r['h'] is None
print('441 complete states, independent Beatty losses and geometric legal set, all hints PASS')
