from common import *
from collections import Counter
p=Path(sys.argv[1]).resolve(); assert sha(p)=='2fa07f0aed32099605dcdb975641becf196569ca679e13c89f9467cbac2f49b7'
def ref(seq,k):
    # Independent fixed slots for SS, explicit bag of residual MG tokens.
    slots=[None]*k; mg=[]; dec=0
    for x in seq:
        idx=next((i for i,r in enumerate(slots)if r and r[0]==x),None)
        if idx is not None:
            q=slots[idx];slots[idx]=(x,q[1]+1,q[2])
        elif None in slots: slots[slots.index(None)]=(x,1,0)
        else:
            i=min(range(k),key=lambda i:(slots[i][1],slots[i][0]));m=slots[i][1];slots[i]=(x,m+1,m)
        distinct=set(mg)
        if x in distinct or len(distinct)<k:mg.append(x)
        else:
            for y in distinct:mg.remove(y)
            dec+=1
    f=Counter(seq);c=Counter(mg);ret={x:(v,e)for x,v,e in [q for q in slots if q]}
    absent=0 if None in slots else min(v for v,e in ret.values())
    rows=[dict(x=x,truth=f[x],ss=ret[x][0]if x in ret else None,error=ret[x][1]if x in ret else None,mg=c[x])for x in range(32)]
    heavy=[x for x in range(32) if f[x]*k>len(seq)]
    for r in rows:
        assert r['mg']<=r['truth']<=r['mg']+dec
        if r['ss'] is None:assert r['truth']<=absent
        else:assert r['ss']-r['error']<=r['truth']<=r['ss']
    assert sum(v for v,e in ret.values())==len(seq) and sum(c.values())+(k+1)*dec==len(seq)
    return dict(rows=rows,absentBound=absent,decrements=dec,heavy=len(heavy),ssHeavy=sum(x in ret for x in heavy),mgHeavy=sum(x in c for x in heavy),ssRetained=len(ret),mgRetained=len(c),ssError=sum(v-f[x]for x,(v,e)in ret.items()),mgError=sum(f[x]-c[x]for x in range(32)))
def tests():
    raw=json.loads((p/'evidence/experiment.json').read_text());rng=random.Random(685)
    cases=[(r['seq'],r['k'])for r in raw]+[([],1),([0]*500,1),(list(range(32))*15,32),([i%32 for i in range(500)],1)]
    cases+=[([rng.randrange(32)for _ in range(rng.randrange(501))],rng.randint(1,32))for _ in range(48)]
    results=candidate(p,'const G=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(c=>G.solve(...c))))')
    for i,(args,r)in enumerate(zip(cases,results)):
        e=ref(*args);assert e==r,(i,e,r)
        if i<len(raw):assert all(raw[i][k]==v for k,v in r.items())
    print('PASS',len(raw),'archived +',len(cases)-len(raw),'new; total',sum(len(a[0])for a in cases),'tokens; all intervals and counts exact')
if __name__=='__main__':tests()
