import sys,json,itertools
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
SHAPES={'L':[(0,0),(1,0),(2,0),(2,1)],'I':[(0,0),(1,0),(2,0),(3,0)],'T':[(0,0),(0,1),(0,2),(1,1)],'S':[(0,0),(0,1),(1,1),(1,2)]}
def normalize(points):
    a=min(x for x,y in points);b=min(y for x,y in points)
    return tuple(sorted((x-a,y-b) for x,y in points))
templates={}
for k,sh in SHAPES.items():
    for sx in (-1,1):
        for sy in (-1,1):
            for swap in (False,True):
                t=normalize([(sx*(y if swap else x),sy*(x if swap else y)) for x,y in sh])
                assert t not in templates or templates[t]==k
                templates[t]=k
assert len(templates)==18
def kind(c,n):
    if len(c)!=4:return None
    return templates.get(normalize([divmod(i,n) for i in c]))
def adjacent(a,b,n):return abs(a//n-b//n)+abs(a%n-b%n)==1
def connected(c,n):
    if not c:return False
    reached={next(iter(c))}
    while True:
        more={i for i in c if any(adjacent(i,j,n) for j in reached)}
        more|=reached
        if more==reached:return reached==set(c)
        reached=more
def valid(puz,b):
    n=puz['n'];R=puz['regions'];B={i for i,v in enumerate(b) if v};groups=set(R)
    pieces={g:kind([i for i in B if R[i]==g],n) for g in groups}
    if None in pieces.values() or not connected(B,n):return False
    for x in range(n-1):
        for y in range(n-1):
            if {x*n+y,x*n+y+1,(x+1)*n+y,(x+1)*n+y+1}<=B:return False
    return not any(adjacent(i,j,n) and R[i]!=R[j] and pieces[R[i]]==pieces[R[j]] for i,j in itertools.combinations(B,2))
def solve(puz):
    n=puz['n'];R=puz['regions'];g=sorted(set(R));assert len(g)==4
    choices=[]
    for a in g:
        region={i for i,x in enumerate(R) if x==a};assert connected(region,n)
        choices.append([c for c in itertools.combinations(region,4) if kind(c,n)])
    out=[];num=0
    for a in itertools.product(*choices):
        num+=1;B=set(itertools.chain(*a));b=[int(i in B) for i in range(n*n)]
        if valid(puz,b):out.append(b)
    return out,num
if __name__=='__main__':
    P=json.loads((p/'puzzles.json').read_text());assert len(P)==4
    want=[solve(x) for x in P];assert all(s==[x['solution']] for (s,n),x in zip(want,P))
    combos=list(itertools.combinations(range(25),4))
    types=candidate(p,'const m=require("./core.js");console.log(JSON.stringify('+json.dumps(combos)+'.map(x=>m.kind(x,5))))')
    assert types==[kind(c,5) for c in combos]
    actual=candidate(p,'const m=require("./core.js"),P=require("./puzzles.json");console.log(JSON.stringify(P.map(x=>m.solve(x))))')
    assert actual==[s for s,n in want]
    print('PASS',sha(p),'all',len(combos),'4-cell shapes by independently constructed transforms, 4 unique solutions, candidate product counts',[n for s,n in want])
