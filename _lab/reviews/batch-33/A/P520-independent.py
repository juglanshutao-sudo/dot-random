import sys,json,math,itertools,random
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
P=(2,3,5,7,11)
def tri(p,n):
    # Compute exact integer binomial coefficient by multiplicative recurrence, then mod p.
    out=[]
    for i in range(n):
        v=1;r=[1]
        for k in range(1,i+1):v=v*(i-k+1)//k;r.append(v%p)
        out.append(r)
    return out
def oracle(n,k,p):
    d=[];v=1
    while True:
        n,a=divmod(n,p);k,b=divmod(k,p);c=math.comb(a,b)%p if a>=b else 0;d.append(dict(a=a,b=b,c=c));v=v*c%p
        if not n and not k:break
    return dict(value=v,digits=d)
if __name__=='__main__':
    cases=[(q,q**int(math.log(512,q)+1e-12)) for q in P]
    cases=[(q,n) for q,n in cases];actual=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(cases)+'.map(([p,n])=>M.triangle(p,n))))')
    total=0
    for (q,n),r in zip(cases,actual):
        a=tri(q,n);assert r==a;total+=n*(n+1)//2
        assert sum(v!=0 for row in r for v in row)==(q*(q+1)//2)**round(math.log(n,q))
    rng=random.Random(520);checks=[]
    for q in P:
        checks.extend((n,k,q) for n in (0,1,11,511,2**53-1) for k in (0,n//2,n))
        for j in range(100):
            n=rng.randrange(1,2**53);k=rng.randrange(n+1);checks.append((n,k,q))
    actual=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(checks)+'.map(x=>M.lucas(...x))))')
    for x,r in zip(checks,actual):assert r==oracle(*x)
    print('PASS',sha(p),'all',total,'exact binomial residues across five prime max-depth triangles,',len(checks),'independent Lucas digit checks incl MAX_SAFE_INTEGER, nonzero formula exact')
