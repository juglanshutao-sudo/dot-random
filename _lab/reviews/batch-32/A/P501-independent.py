import sys,json,itertools,collections,random
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def geom(w,h):
    tris=[];edges=collections.defaultdict(list)
    for i in range(w*h):
        x=2*(i%w);y=2*(i//w);corners=[(x,y),(x+2,y),(x+2,y+2),(x,y+2)];C=(x+1,y+1)
        for k in range(4):
            t=[corners[k],corners[(k+1)%4],C];j=len(tris);tris.append(t)
            for a,b in zip(t,t[1:]+t[:1]):edges[tuple(sorted((a,b)))].append(j)
    adj=[set() for _ in tris]
    for m in edges.values():
        if len(m)==2:a,b=m;adj[a].add(b);adj[b].add(a)
    return tris,adj
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def hull(pts):
    pts=sorted(set(pts));res=[]
    for seq in (pts,pts[::-1]):
        h=[]
        for v in seq:
            while len(h)>=2 and cross(h[-2],h[-1],v)<=0:h.pop()
            h.append(v)
        res.extend(h[:-1])
    return res
def rectangle(puz,b,G):
    tris,adj=G;W=set()
    for i,s in enumerate(b):
        if s==0:W.update(range(4*i,4*i+4))
        elif s>0:W.update([4*i+(s+1)%4,4*i+(s+2)%4])
    while W:
        q=[W.pop()]
        for u in q:
            for v in adj[u]&W:W.remove(v);q.append(v)
        H=hull([v for i in q for v in tris[i]])
        if len(H)!=4:return False
        # Convex hull exactly a right-angled quadrilateral and area equals sum of atomic nonoverlapping triangle areas.
        for i,v in enumerate(H):
            a=H[(i-1)%4];b=H[(i+1)%4]
            if sum((x-y)*(z-y) for x,y,z in zip(a,v,b))!=0:return False
        area2=abs(sum(x[0]*y[1]-x[1]*y[0] for x,y in zip(H,H[1:]+H[:1])))
        if area2!=2*len(q):return False
    return True
def clue(puz,b,i):
    w=puz['w'];return sum(v>0 and abs(j//w-i//w)+abs(j%w-i%w)==1 for j,v in enumerate(b))
def solve(puz):
    w,h=puz['w'],puz['h'];G=geom(w,h);cl={int(k):v for k,v in puz['clues'].items()}
    free=[i for i in range(w*h) if i not in cl];out=[]
    for vals in itertools.product(range(5),repeat=len(free)):
        b=[-1]*w*h
        for i,s in zip(free,vals):b[i]=s
        if all(clue(puz,b,i)==v for i,v in cl.items()) and rectangle(puz,b,G):out.append(b)
    return out
if __name__=='__main__':
    P=json.loads((p/'puzzles.json').read_text());assert len(P)==4
    want=[solve(x) for x in P];assert want==[[x['solution']] for x in P]
    actual=candidate(p,'const M=require("./core.js"),P=require("./puzzles.json");console.log(JSON.stringify(P.map(x=>M.solve(x))))');assert actual==want
    rng=random.Random(501);extra=[]
    for puz in P:
        for _ in range(250):
            b=[-1 if str(i) in puz['clues'] else rng.randrange(5) for i in range(puz['w']*puz['h'])];extra.append((puz,b))
    actual=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(([p,b])=>({rect:M.rectangles(p,b),valid:M.valid(p,b)}))))')
    for (puz,b),r in zip(extra,actual):
        ok=rectangle(puz,b,geom(puz['w'],puz['h']));assert r['rect']==ok
        assert r['valid']==(ok and all(clue(puz,b,int(i))==v for i,v in puz['clues'].items()))
    print('PASS',sha(p),'4 unique puzzles, exhaustive assignment counts',[5**(x['w']*x['h']-len(x['clues'])) for x in P],',1000 full rectangle/valid checks independent convex hull right angles and exact covered area')
