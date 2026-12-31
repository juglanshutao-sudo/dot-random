from common import *
from itertools import permutations,product
p=Path(sys.argv[1]).resolve();assert sha(p)=='0934d515038f0ad357fac5e4685d7a620c8e113b5dc0d275ad25dbaa43991436'
levels=json.loads((p/'levels.json').read_text())
def line(a,b):
    ax,ay=a%5,a//5;bx,by=b%5,b//5
    if a==b or (ax!=bx and ay!=by):return None
    return {(x,y)for x in range(min(ax,bx),max(ax,bx)+1)for y in range(min(ay,by),max(ay,by)+1)}
def ref(l,s,a,b):
    if a in l['w'] and b in l['b']:a,b=b,a
    if a not in l['b'] or b not in l['w']:return None
    if any(a in q or b in q for q in s):return None
    seg=line(a,b)
    if seg is None:return None
    dots={(x%5,x//5)for x in l['b']+l['w'] if x not in (a,b)}
    if seg&dots:return None
    if any(seg&line(x,y)for x,y in s):return None
    return s+[[a,b]]
def solve(l):
    out=[]
    for white in permutations(l['w']):
        s=[]
        for a,b in zip(l['b'],white):
            s=ref(l,s,a,b)
            if s is None:break
        if s is not None:out.append(s)
    return out
def tests():
    cases=[];counts=[]
    for l in levels:
        solution=solve(l);assert solution==[[list(x)for x in zip(l['b'],l['solution'])]]
        todo=[[]];seen={()}
        while todo:
            s=todo.pop()
            for a,b in product(l['b']+l['w'],repeat=2):
                n=ref(l,s,a,b);cases.append([l,s,a,b,n])
                if n is not None:
                    k=tuple(sorted(map(tuple,n)))
                    if k not in seen:seen.add(k);todo.append(n)
        counts.append(len(seen))
    for i in range(0,len(cases),300):
        part=cases[i:i+300]
        result=candidate(p,'const C=require("./core");console.log(JSON.stringify('+json.dumps(part)+'.map(([l,s,a,b,n])=>C.link(l,s,a,b))))')
        assert result==[q[-1]for q in part]
    print('PASS 4 unique matchings exhaustive 120 permutations each;',counts,'reachable partial states;',len(cases),'ordered pair attempts checked')
if __name__=='__main__':tests()
