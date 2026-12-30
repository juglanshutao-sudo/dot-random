import sys,json,csv,math
from pathlib import Path
import numpy as np
from scipy.special import jn_zeros,jv
from scipy.optimize import brentq
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def oracle(m,n,bracket):
    roots=jn_zeros(m,6);root=roots[n-1];beta=(n+m/2-.25)*math.pi;corr=beta-(4*m*m-1)/(8*beta)
    a,b=bracket;assert a<=root<=b
    conv=[]
    for N in (16,32,64,128,256):
        t=np.arange(N)*2*np.pi/N
        def J(x):return float(np.real(np.mean(np.exp(1j*(m*t-x*np.sin(t))))))
        u,v=J(a),J(b)
        x=brentq(J,a,b,xtol=2e-14) if u*v<=0 else None
        conv.append(dict(N=N,x=x,err=None if x is None else abs(x-root)/root))
    return dict(root=root,beta=beta,corr=corr,errBeta=abs(beta-root)/root,errCorr=abs(corr-root)/root,conv=conv,nodes=(roots[:n-1]/root).tolist())
def check(r):
    a=oracle(r['m'],r['n'],r['bracket'])
    for k in ('root','beta','corr','errBeta','errCorr'):assert abs(r[k]-a[k])<1e-12
    assert r['res']<1e-12 and abs(jv(r['m'],r['root']))<1e-12
    np.testing.assert_allclose(r['nodes'],a['nodes'],atol=1e-13,rtol=0)
    for x,y in zip(r['conv'],a['conv']):
        assert x['N']==y['N']
        if y['x'] is None:assert x['x'] is None and x['err'] is None
        else:assert abs(x['x']-y['x'])<1e-11 and abs(x['err']-y['err'])<1e-12
    return a
if __name__=='__main__':
    raw=json.loads((p/'evidence/experiment.json').read_text());R=raw['data'];assert len(R)==36
    assert [(r['m'],r['n']) for r in R]==[(m,n) for m in range(6) for n in range(1,7)]
    for r in R:check(r)
    csvs=list(csv.DictReader((p/'evidence/summary.csv').open()));assert len(csvs)==36
    for r,c in zip(R,csvs):
        assert all(float(c[k])==r[k] for k in ('m','n','root','errBeta','errCorr'))
        for z in r['conv']:
            q=c[f"N{z['N']}err"];assert q=='NA' if z['err'] is None else float(q)==z['err']
    data=candidate(p,'const M=require("./model.js");console.log(JSON.stringify(M.sweep()))');assert data==R
    summary=raw['summary'];assert summary['count']==36
    assert summary['correctionBetter']==sum(r['errCorr']<r['errBeta'] for r in R) and summary['plainBetter']==sum(r['errBeta']<r['errCorr'] for r in R)
    assert summary['maxBeta']==max(r['errBeta'] for r in R) and summary['maxCorr']==max(r['errCorr'] for r in R)
    for i,s in enumerate(summary['conv']):
        found=[r['conv'][i]['err'] for r in R if r['conv'][i]['err'] is not None]
        assert s['found']==len(found) and s['maxErr']==max(found)
    print('PASS',sha(p),'36 scipy Bessel roots and 180 independent complex quadrature/brentq brackets, node ratios, residuals and all archive CSV, summary',summary)
