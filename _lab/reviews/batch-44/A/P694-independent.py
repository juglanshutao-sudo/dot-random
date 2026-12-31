from common import *
from functools import lru_cache
p=Path(sys.argv[1]).resolve();assert sha(p)=='0c4836279421707d7fd6e67b88d8d662a21ab06d5f084efe5365313fb23e7b4f'
def children(mask):
    changes=[];n=mask.bit_length()
    for i in range(n):
        for length in (1,2):
            bits=((1<<length)-1)<<i
            if mask&bits==bits:changes.append(mask^bits)
    return changes
@lru_cache(None)
def grundy(mask):
    g={grundy(n)for n in children(mask)};k=0
    while k in g:k+=1
    return k
def tests():
    s=0
    for n in (7,12,16):
        result=candidate(p,'const C=require("./core");let n='+str(n)+';console.log(JSON.stringify(Array.from({length:1<<n},(_,m)=>C.value(Array.from({length:n},(_,i)=>!!(m&(1<<i)))))))')
        e=[grundy(mask)for mask in range(1<<n)]
        assert e==result;s+=len(e)
    rng=random.Random(694);cases=[]
    for n in (7,12,16):
        for m in range(1<<n) if n==7 else [rng.randrange(1<<n)for i in range(300)]:
            for i in range(-1,n+1):
                for length in [1,2]:
                    bits=((1<<length)-1)<<i if i>=0 else 0
                    expected=m^bits if i>=0 and i+length<=n and m&bits==bits else None
                    cases.append([n,m,i,length,expected])
    for off in range(0,len(cases),2000):
        part=cases[off:off+2000]
        actual=candidate(p,'const C=require("./core");console.log(JSON.stringify('+json.dumps(part)+'.map(([n,m,i,len])=>{let a=C.move(Array.from({length:n},(_,j)=>!!(m&(1<<j))),i,len);return a===null?null:a.reduce((s,v,j)=>s+(v?1<<j:0),0)})))')
        assert actual==[c[-1]for c in part]
    print('PASS all',s,'masks up to 16 pins independent full-game mex; plus',len(cases),'exact legal/illegal move results')
if __name__=='__main__':tests()
