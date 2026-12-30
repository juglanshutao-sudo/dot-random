import sys,json,itertools,collections,random
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def generate(n,m,seed,mode):
    s=seed
    def rand(k):
        nonlocal s
        s=(s*1664525+1013904223)%2**32
        return s*k//2**32
    chars='abcde'
    if mode=='uniform':return ''.join(chars[rand(5)] for i in range(n)),''.join(chars[rand(5)] for i in range(m))
    if mode=='periodic':
        k=rand(5);return ''.join(chars[(i+k)%3] for i in range(n)),''.join(chars[(i+k+1)%3] for i in range(m))
    t='a'*n;pat='a'*(m-1)+'d'
    if n>=m and seed%2==0:
        i=rand(n-m+1);t=t[:i]+pat+t[i+m:]
    return t,pat
def oracle(s,p,q):
    n,m=len(s),len(p)
    def hashword(a):return sum((ord(c)+1)*pow(257,len(a)-1-j,q) for j,c in enumerate(a))%q
    h=hashword(p);rows=[];pos=[]
    for i in range(n-m+1):
        w=s[i:i+m];z=hashword(w)
        if z!=h:r=dict(i=i,hash=z,state='miss',checks=0)
        else:
            mismatch=next((j for j,(a,b) in enumerate(zip(w,p)) if a!=b),None)
            if mismatch is None:pos.append(i)
            r=dict(i=i,hash=z,state='match' if mismatch is None else 'collision',checks=m if mismatch is None else mismatch+1)
        rows.append(r)
    # Prefix borders computed exhaustively and not by candidate prefix construction.
    pi=[max(k for k in range(i+1) if p[:k]==p[i+1-k:i+1]) for i in range(m)]
    def comparison(c,border):
        k=0
        while True:
            k+=1
            if c==p[border]:return border+1,k
            if border==0:return 0,k
            border=pi[border-1]
    pc=sum(comparison(p[i],pi[i-1])[1] for i in range(1,m))
    kmp=[];border=0;sc=0
    for i,c in enumerate(s):
        border,k=comparison(c,border);sc+=k
        if border==m:kmp.append(i-m+1);border=pi[-1]
    assert pos==kmp==[i for i in range(n-m+1) if s[i:i+m]==p]
    return dict(n=n,m=m,q=q,patternHash=h,positions=pos,kmpPositions=kmp,rows=rows,
        hashChecks=len(rows),candidates=sum(r['state']!='miss' for r in rows),verifications=sum(r['checks'] for r in rows),
        collisions=sum(r['state']=='collision' for r in rows),rolls=max(0,len(rows)-1),prefixComparisons=pc,searchComparisons=sc,pi=pi)
if __name__=='__main__':
    raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==216
    expected=list(itertools.product(['uniform','periodic','nearhit'],[32,128,1024],[4,16],[3,101,1000003],range(1,5)))
    assert [(r['mode'],r['n'],r['m'],r['q'],r['seed']) for r in raw]==expected
    totals=collections.defaultdict(collections.Counter)
    for r in raw:
        s,pat=generate(r['n'],r['m'],r['seed'],r['mode']);assert (s,pat)==(r['s'],r['p'])
        o=oracle(s,pat,r['q'])
        assert all(r[k]==v for k,v in o.items() if k!='rows'),(r,o)
        totals[r['q']].update(q=0,cases=1,matches=len(o['positions']),hashChecks=o['hashChecks'],candidates=o['candidates'],collisions=o['collisions'],verifications=o['verifications'],kmpPrefix=o['prefixComparisons'],kmpSearch=o['searchComparisons'])
    summary=json.loads((p/'evidence/experiment-summary.txt').read_text());assert summary['total']==216
    for r in summary['results']:q=r['q'];assert {**totals[q],'q':q}==r
    extra=[(s,pat,q) for s,pat in [('', 'a'),('a','long'),('aaa','aa'),('𠮷a𠮷a🌿','𠮷a'),('a🌿'*1024,'a🌿'*64),('a'*2048,'a'*127+'b')] for q in (3,5,17,101,1000003)]
    actual=candidate(p,'const M=require("./model.js"); console.log(JSON.stringify('+json.dumps(extra)+'.map(x=>M.run(...x))))')
    for (s,pat,q),r in zip(extra,actual):assert r==oracle(s,pat,q)
    print('PASS',sha(p),'216 archive independently regenerated, direct polynomial hash each window, brute border table, all exact counters and positions,',len(extra),'full row boundary and Unicode cases',dict(totals))
