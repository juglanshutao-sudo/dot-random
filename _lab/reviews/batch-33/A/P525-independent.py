import sys,json,itertools,functools,math
from pathlib import Path
import numpy as np
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
@functools.lru_cache(None)
def depths(n):
    if n==0:return [()]
    return [tuple(x+1 for x in a)+(1,)+tuple(x+1 for x in b) for k in range(n) for a in depths(k) for b in depths(n-k-1)]
@functools.lru_cache(None)
def D_matrix(n):return np.array(depths(n),dtype=np.int64)
def gen(n,seed,mode):
    out=[]
    for _ in range(n):
        seed=(1664525*seed+1013904223)%2**32;x=seed/2**32
        out.append(1+int(x*15) if mode=='uniform' else 1+int(x**4*100) if mode=='skew' else 0 if x<.6 else 1+int(x*25))
    return out
def oracle(w):
    n=len(w);D=[[None]*n for _ in w];roots=[[None]*n for _ in w]
    # Independent direct weighted depth enumeration of every BST shape for each interval.
    for L in range(1,n+1):
        mat=D_matrix(L)
        for l in range(n-L+1):
            costs=mat@np.array(w[l:l+L],dtype=np.int64);best=int(costs.min())
            mask=mat[costs==best]
            D[l][l+L-1]=best;roots[l][l+L-1]=l+int(np.argmin(np.argmax(mask==1,axis=1)))
            # argmin above returns shape index; explicit root-index minimum instead.
            roots[l][l+L-1]=l+int(np.min(np.argmax(mask==1,axis=1)))
    def tree(l,r,median=False):
        if l>r:return None
        if median:k=next(k for k in range(l,r+1) if 2*sum(w[l:k+1])>=sum(w[l:r+1]))
        else:k=roots[l][r]
        return dict(key=k+1,left=tree(l,k-1,median),right=tree(k+1,r,median))
    def audit(t):
        paths=[]
        def visit(s,path):
            if s is None:return
            path=path+[s['key']];k=s['key'];paths.append(dict(key=k,frequency=w[k-1],path=path,comparisons=len(path),weighted=w[k-1]*len(path)))
            visit(s['left'],path);visit(s['right'],path)
        visit(t,[]);paths.sort(key=lambda r:r['key'])
        return dict(tree=t,paths=paths,cost=sum(r['weighted'] for r in paths))
    return dict(w=w,total=sum(w),optimal=audit(tree(0,n-1)),median=audit(tree(0,n-1,True)),oracle=D[0][-1],enumerated=len(depths(n)),D=D,roots=roots)
if __name__=='__main__':
    R=json.loads((p/'evidence/experiment.json').read_text());assert len(R)==54
    exp=list(itertools.product((4,7,10),('uniform','skew','sparse'),range(1,7)))
    assert [(x['n'],x['mode'],x['seed']) for x in R]==exp
    for r in R:
        w=gen(r['n'],r['seed'],r['mode']);assert w==r['w']
        a=oracle(w);assert {k:v for k,v in r.items() if k not in ('n','mode','seed')}==a
    extra=[[0],[0]*10,[10000]*10,[0,10000,0,0,10000,0,0,1,0,10000],[1,2,1,2],[0,1,0,1,0]]
    extra.extend(gen(n,s,m) for n in (2,9) for s in (0,4294967295) for m in ('uniform','skew','sparse'))
    actual=candidate(p,'const m=require("./model.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(x=>m.solve(x))))')
    for w,r in zip(extra,actual):assert r==oracle(w)
    s=dict(cases=54,medianTies=sum(r['median']['cost']==r['optimal']['cost'] for r in R),medianWorse=sum(r['median']['cost']>r['optimal']['cost'] for r in R),totalOptimal=sum(r['optimal']['cost'] for r in R),totalMedian=sum(r['median']['cost'] for r in R),maxExtra=max(r['median']['cost']-r['optimal']['cost'] for r in R),enumerated=sum(r['enumerated'] for r in R))
    assert s==json.loads((p/'evidence/experiment-summary.txt').read_text())
    print('PASS',sha(p),'54 archived+18 boundary cases independent full Catalan in-order depth vectors per interval, exact DP tables/tie roots/trees/paths/costs and actual summary',s)
