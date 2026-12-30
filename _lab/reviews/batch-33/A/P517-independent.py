import sys,json,itertools,collections
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def shape(w,h,s):return ('+' if w==h else '-' if w>h else '|')==s
def corners(b,w,h):
    return not any(all(v>=0 for v in q) and len(set(q))==4 for y in range(h-1) for x in range(w-1) for q in [[b[y*w+x],b[y*w+x+1],b[(y+1)*w+x],b[(y+1)*w+x+1]]])
def candidates(puz):
    w,h=puz['w'],puz['h'];clues={int(i):v for i,v in puz['clues'].items()};rows=[]
    for x0,x1,y0,y1 in itertools.product(range(w),range(w),range(h),range(h)):
        if x0>x1 or y0>y1:continue
        c={y*w+x for y in range(y0,y1+1) for x in range(x0,x1+1)};k=c&clues.keys()
        if len(k)!=1:continue
        k=next(iter(k))
        if shape(x1-x0+1,y1-y0+1,clues[k]):rows.append((k,c))
    return rows
def solve(puz):
    w,h=puz['w'],puz['h'];rows=candidates(puz);out=[]
    # Exact cover chooses the most constrained uncovered cell, no clue-order recursion.
    def walk(b):
        uncovered={i for i,k in enumerate(b) if k<0}
        if not uncovered:
            if corners(b,w,h):out.append(b[:])
            return
        avail=[(k,c) for k,c in rows if c<=uncovered]
        i=min(uncovered,key=lambda i:sum(i in c for k,c in avail))
        for k,c in avail:
            if i not in c:continue
            a=b[:]
            for j in c:a[j]=k
            if corners(a,w,h):walk(a)
    walk([-1]*w*h);return out
def place(puz,b,k,i,j):
    w=puz['w'];x0,x1=sorted((i%w,j%w));y0,y1=sorted((i//w,j//w));c={y*w+x for y in range(y0,y1+1) for x in range(x0,x1+1)}
    if (k,c) not in candidates(puz):return None
    a=[-1 if v==k else v for v in b]
    if any(a[i]>=0 for i in c):return None
    for i in c:a[i]=k
    return a if corners(a,puz['w'],puz['h']) else None
if __name__=='__main__':
    P=json.loads((p/'puzzles.json').read_text());assert len(P)==4
    want=[solve(x) for x in P];assert want==[[x['solution']] for x in P]
    actual=candidate(p,'const M=require("./core.js"),P=require("./puzzles.json");console.log(JSON.stringify(P.map(x=>M.solve(x))))');assert actual==want
    cases=[]
    for x in P:
        b=[-1]*16
        for k in map(int,x['clues']):
            # Every possible corner pair on initial and evolving partial boards.
            cases.extend((x,b[:],k,i,j) for i,j in itertools.product(range(16),repeat=2))
            cells=[i for i,v in enumerate(x['solution']) if v==k];b=place(x,b,k,min(cells),max(cells));assert b
    for k in range(0,len(cases),100):
        actual=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(cases[k:k+100])+'.map(x=>M.place(...x))))')
        for a,r in zip(cases[k:k+100],actual):assert r==place(*a)
    print('PASS',sha(p),'four unique most-constrained-cell exact cover solutions,',len(cases),'full corner pair candidate/overlap/shape/corner placement checks')
