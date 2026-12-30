import math,sys,json,csv
import numpy as np
from scipy.special import ellipe
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def independent(a,q,n):
    ref=4*a*ellipe(1-q*q)
    I=math.pi*a*(3+3*q-math.sqrt((3+q)*(1+3*q)))
    h=(1-q)**2/(1+q)**2
    II=math.pi*a*(1+q)*(1+3*h/(10+math.sqrt(4-3*h)))
    ang=np.linspace(0,np.pi/2,n+1,dtype=np.longdouble);v=np.sqrt(np.sin(ang)**2+q*q*np.cos(ang)**2)
    sim=float(4*a*(v[0]+v[-1]+4*v[1:-1:2].sum()+2*v[2:-1:2].sum())*np.pi/(6*n))
    points=np.arange(4*n+1,dtype=np.longdouble)*np.longdouble(2*np.pi)/(4*n)
    chord=float(a*np.hypot(np.diff(np.cos(points)),q*np.diff(np.sin(points))).sum())
    return ref,[I,II,sim,chord]
if __name__=='__main__':
    raw=json.loads((p/'evidence/experiment.json').read_text())
    assert raw['n']==64 and raw['sampleCount']==len(raw['data'])==41
    maxref=maxrel=0
    for row in raw['data']:
        q=row['q'];ref,approx=independent(1,q,64)
        maxref=max(maxref,abs(row['ref']/ref-1))
        assert math.isclose(row['ref'],ref,rel_tol=1e-12)
        for v,x in zip(row['rel'],approx):
            maxrel=max(maxrel,abs(v-(x-ref)/ref));assert abs(v-(x-ref)/ref)<1e-12
    for i,c in enumerate(csv.DictReader((p/'evidence/summary.csv').open())):
        v=max(raw['data'],key=lambda r:abs(r['rel'][i]))
        assert float(c['max_relative_error'])==abs(v['rel'][i])
        assert float(c['q_at_max'])==v['q']
    cases=[(a,q,n) for a in (.01,10000) for q in (.001,.002,.1,.5,.999999999,1) for n in (8,4096)]
    results=candidate(p,'const m=require("./model.js"); console.log(JSON.stringify('+json.dumps(cases)+'.map(a=>m.calc(...a))))')
    for (a,q,n),r in zip(cases,results):
        ref,approx=independent(a,q,n)
        assert math.isclose(r['reference'],ref,rel_tol=1e-12)
        assert math.isclose(r['e'],math.sqrt((1-q)*(1+q)),rel_tol=1e-12)
        for row,x in zip(r['rows'],approx):
            assert math.isclose(row['p'],x,rel_tol=1e-12)
            assert abs(row['rel']-(x-ref)/ref)<1e-12
        assert r['rows'][3]['p']<ref
    print('PASS',sha(p),'41 archived,24 extra, independent scipy ellipe, vector Simpson/chord Ramanujan and CSV; max rel reference',maxref,'signed error discrepancy',maxrel)
