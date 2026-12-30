import sys,json,gzip,hashlib,itertools,collections,random
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def generate(n,seed,mode):
    vals=[]
    for i in range(n):
        seed=(1664525*seed+1013904223)%2**32
        vals.append((seed*9)//2**32-4 if mode=='duplicates' else seed-2**32 if seed>=2**31 else seed)
    if mode=='sorted':vals.sort()
    if mode=='reverse':vals.sort(reverse=True)
    return vals
def oracle(a):
    n=len(a);A=[dict(key=k,id=i) for i,k in enumerate(a)]
    ref=sorted(A,key=lambda r:(r['key'],r['id']))
    rt=[]
    for p in range(4):
        b=2**(8*(p+1));z=sorted(A,key=lambda r:((r['key']+2**31)%b,r['id']))
        c=collections.Counter(((r['key']+2**31)//(2**(8*p)))%256 for r in A)
        rt.append(dict(pass_=p+1,records=z,histogram=[c[i] for i in range(256)]))
    rt=[{'pass':x['pass_'],'records':x['records'],'histogram':x['histogram']} for x in rt]
    mt=[];w=1;mc=0
    while w<n:
        z=[]
        for start in range(0,n,2*w):
            end=min(n,start+2*w);L=A[start:start+w];R=A[start+w:end]
            merged=sorted(A[start:end],key=lambda r:(r['key'],r['id']))
            # In the stable merged run, the first last-record of either side is when comparisons stop.
            if L and R:
                ids={r['id']:i for i,r in enumerate(merged)}
                mc+=1+min(max(ids[x['id']] for x in L),max(ids[x['id']] for x in R))
            z+=merged
        mt.append(dict(width=2*w,records=z));w*=2
    mw=n*len(mt)
    return dict(input=A,ref=ref,radix=dict(records=ref,trace=rt,reads=8*n,writes=4*n,bucketIterations=1024,countIncrements=4*n,scatterIncrements=4*n,comparisons=0),merge=dict(records=ref,trace=mt,reads=mw+mc,writes=mw,comparisons=mc))
if __name__=='__main__':
    raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0]
    R=json.loads(raw);assert len(R)==72
    expected=list(itertools.product((16,128,512),('uniform','sorted','reverse','duplicates'),range(1,7)))
    assert [(r['n'],r['mode'],r['seed']) for r in R]==expected
    totals=collections.defaultdict(collections.Counter)
    for r in R:
        a=generate(r['n'],r['seed'],r['mode']);assert a==r['a'];z=oracle(a)
        for k in ('radix','merge'):assert r[k]=={x:v for x,v in z[k].items() if x!='trace'}
        totals[str(r['n'])].update(cases=1,radixReads=z['radix']['reads'],radixWrites=z['radix']['writes'],bucketIterations=z['radix']['bucketIterations'],mergeReads=z['merge']['reads'],mergeWrites=z['merge']['writes'],mergeComparisons=z['merge']['comparisons'])
    summary=json.loads((p/'evidence/experiment-summary.txt').read_text());assert summary==dict(total=72,results=totals)
    extra=[[],[0],[-2147483648,2147483647,-1,0,0,-2147483648],[-1,0,255,256,-257,-256]*3, [1]*2048]
    extra.extend(generate(n,s,m) for n in (17,2048) for m in ('uniform','reverse','duplicates') for s in (0,4294967295))
    actual=candidate(p,'const m=require("./model.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(a=>m.run(a))))')
    for a,r in zip(extra,actual):assert r==oracle(a)
    print('PASS',sha(p),'72 archive+SHA, independent generator/stable sort low-bit prefix per pass and merge segment rank comparison formula, all counters, 17 full trace extra cases incl 2048',dict(totals))
