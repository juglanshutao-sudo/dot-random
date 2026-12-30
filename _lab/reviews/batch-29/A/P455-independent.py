import sys,json,csv,math
import numpy as np
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve();N=48
Y,X=np.meshgrid(np.arange(N)+.5,np.arange(N)+.5,indexing='ij');xy=np.column_stack([X.ravel(),Y.ravel()])
def init(k,s):
    pool=list(range(N*N));r=[]
    for i in range(k):
        s=(s*1664525+1013904223)%2**32;j=i+s*(N*N-i)//2**32
        pool[i],pool[j]=pool[j],pool[i]
        q=pool[i];r.append([q%N+.5,q//N+.5])
    return np.array(r)
def calc(c):
    # Independently vectorize distances by center and retain sequential tolerance comparison.
    d=np.full(N*N,np.inf);labels=np.full(N*N,-1,dtype=int)
    for i,(a,b) in enumerate(c):
        z=(xy[:,0]-a)**2+(xy[:,1]-b)**2
        sel=z<d-1e-10
        labels[sel]=i;d[sel]=z[sel]
    k=len(c);counts=np.bincount(labels,minlength=k);total=N*N/k
    cv=np.sqrt(np.sum((counts-total)**2)/k)/total
    mse=math.fsum(d)/(N**4)
    sums=np.stack([np.bincount(labels,weights=xy[:,i],minlength=k) for i in (0,1)],axis=1)
    nextc=np.array([sums[i]/counts[i] if counts[i] else c[i] for i in range(k)])
    return dict(centers=c.tolist(),counts=counts.tolist(),labels=labels.tolist(),cv=cv,mse=mse),nextc
def verify(k,seed,states,labels=False):
    c=init(k,seed);s0=None;old=None
    for i,a in enumerate(states):
        b,c=calc(c)
        np.testing.assert_allclose(a['centers'],b['centers'],rtol=0,atol=3e-12)
        assert a['counts']==b['counts']
        if labels:assert a['labels']==b['labels']
        assert abs(a['cv']-b['cv'])<1e-12 and abs(a['mse']-b['mse'])<1e-12
        if old is not None:assert b['mse']<=old['mse']+1e-12
        old=b
        if s0 is None:s0=b
    return s0,b
if __name__=='__main__':
    rows=json.loads((p/'evidence/raw.json').read_text());assert len(rows)==24
    expected=[(k,s) for k in (8,16,24) for s in (0,1,7,31,101,409,2048,4294967295)]
    assert [(x['k'],x['seed']) for x in rows]==expected
    outcomes=[]
    csvdata=list(csv.DictReader((p/'evidence/metrics.csv').open()));assert len(csvdata)==216
    for ix,row in enumerate(rows):
        assert len(row['steps'])==9
        outcomes.append(verify(row['k'],row['seed'],row['steps']))
        for i,s in enumerate(row['steps']):
            y=csvdata[ix*9+i]
            expected=dict(points=row['k'],seed=row['seed'],iteration=i,mse_normalized=s['mse'],rms_normalized=math.sqrt(s['mse']),cell_area_cv=s['cv'],min_cells=min(s['counts']),max_cells=max(s['counts']))
            assert all(math.isclose(float(y[k]),v,rel_tol=1e-14,abs_tol=1e-14) for k,v in expected.items())
    extra=[(k,s,it) for k,s in ((4,0),(32,4294967295),(18,42),(31,1234),(7,1)) for it in (0,12)]
    data=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(x=>M.run(...x))))')
    for (k,s,it),states in zip(extra,data):assert len(states)==it+1;verify(k,s,states,True)
    for metric in ('mse','cv'):
        d=[b[metric]-a[metric] for a,b in outcomes]
        print(metric,'decrease/tie/increase',sum(x<-1e-12 for x in d),sum(abs(x)<=1e-12 for x in d),sum(x>1e-12 for x in d))
    print('PASS',sha(p),'216 archive states plus',sum(len(x) for x in data),'extra including all labels, deterministic initial sample, centroid updates, counts, energy and CSV')
