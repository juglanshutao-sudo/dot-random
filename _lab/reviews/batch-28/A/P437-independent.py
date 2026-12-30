from pathlib import Path
import json,sys,itertools
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def totals(n,b,clues):
    black={i for i,x in enumerate(b) if x}
    components=[{i} for i in black]
    # Merge component sets when any members have Manhattan distance one.
    def adjacent(a,b):return abs(a//n-b//n)+abs(a%n-b%n)==1
    while True:
        pair=next(((i,j) for i in range(len(components)) for j in range(i) if any(adjacent(a,b) for a in components[i] for b in components[j])),None)
        if pair is None:break
        i,j=pair;components[j]|=components[i];components.pop(i)
    return {str(c):sum(len(s) for s in components if any(adjacent(c,i) for i in s)) for c in map(int,clues)}
def solve(puz):
    n=puz['n'];clues=puz['clues'];assert len(clues)==7
    free=[i for i in range(n*n) if str(i) not in clues];options=[]
    for bits in itertools.product((0,1),repeat=len(free)):
        b=[0]*n*n
        for i,v in zip(free,bits):b[i]=v
        if totals(n,b,clues)==clues:options.append(b)
    return options
if __name__=='__main__':
    P=json.loads((p/'puzzles.json').read_text());assert len(P)==4
    want=[solve(x) for x in P]
    assert all(s==[x['solution']] for s,x in zip(want,P))
    actual=candidate(p,'const M=require("./core.js"),P=require("./puzzles.json");console.log(JSON.stringify(P.map(x=>M.solve(x))))')
    assert actual==want
    print('PASS',sha(p),'4×512 assignments independent set-merging component scores, unique solutions equal stored and actual model')
