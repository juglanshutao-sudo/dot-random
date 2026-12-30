from pathlib import Path
import sys,json,csv,math,subprocess
import numpy as np
from scipy.linalg import expm
p=Path(sys.argv[1]).resolve()
base=[dict(w=2,z=z,x0=1,v0=0,T=10,h=h) for z in [0,.05,.2,1,2] for h in [.025,.05,.1,.2,.4]]
extra=[dict(w=2.7,z=z,x0=-.8,v0=.9,T=3.77,h=.123) for z in [0,.7,.999999,1,1.000001,2.9]]+[dict(w=2,z=.4,x0=0,v0=0,T=2,h=.1)]
cases=base+extra
obs=json.loads(subprocess.check_output(['node','-e','const M=require(process.argv[1]); console.log(JSON.stringify(JSON.parse(process.argv[2]).map(p=>M.simulate(p))))',str(p/'model.js'),json.dumps(cases)],text=True))
max_err=0; max_metric_err=0; best=0
for i,(c,res) in enumerate(zip(cases,obs)):
    w,z,h,T=c['w'],c['z'],c['h'],c['T']
    A=np.array([[0.,1.],[-w*w,-2*z*w]])
    init=np.array([c['x0'],c['v0']])
    E=lambda s:(s[1]**2+w*w*s[0]**2)/2
    a={m:init.copy() for m in ('euler','semi','rk4')}
    errs={m:[] for m in a}; prev=0.; Es={m:[] for m in a}; eexact=[]
    for j,row in enumerate(res['rows']):
        t=row['t']; dt=t-prev; prev=t
        assert j==0 or dt>0
        assert dt<=h+1e-10
        exact=expm(A*t)@init;eexact.append(E(exact))
        for m in a:
            I=np.eye(2); B=A*dt
            if m=='euler': M=I+B
            elif m=='semi':
                M=np.array([[1-w*w*dt*dt,dt*(1-2*z*w*dt)],[-w*w*dt,1-2*z*w*dt]])
            else: M=I+B+B@B/2+B@B@B/6+B@B@B@B/24
            a[m]=M@a[m]; errs[m].append(abs(a[m][0]-exact[0]));Es[m].append(E(a[m]))
        for k,v in (('exact',exact),*a.items()):
            o=row[k]
            error=max(abs(o['x']-v[0])/max(1.,abs(v[0])),abs(o['v']-v[1])/max(1.,abs(v[1])))
            max_err=max(error,max_err)
            assert error<4e-9, (i,j,k,error)
    assert abs(res['rows'][-1]['t']-T)<1e-12
    assert max(np.diff(eexact))<1e-10
    expected={}
    for m,arr in errs.items():
        rms=math.sqrt(sum(x*x for x in arr)/len(arr));mr=max(arr)
        expected[m]=rms
        error=abs(res['metrics'][m]['rms']-rms)/max(1.,abs(rms))
        max_metric_err=max(max_metric_err,error)
        assert error<4e-9
        assert abs(res['metrics'][m]['max']-mr)<4e-9*max(1.,mr)
        assert res['metrics'][m]['finalRatio'] is None if E(init)==0 else abs(res['metrics'][m]['finalRatio']-Es[m][-1]/E(init))<4e-9*max(1.,Es[m][-1]/E(init))
    if i<len(base):
        best+=expected['rk4']<min(expected['euler'],expected['semi'])
# Independently verify stored experiment file summaries, not merely author data.
with open(p/'evidence/grid.csv') as f: rows=list(csv.DictReader(f))
assert len(rows)==len(base)*3
for i,r in enumerate(rows):
    c=base[i//3];m=r['method'];ref=obs[i//3]['metrics'][m]
    assert float(r['z'])==c['z'] and float(r['h'])==c['h']
    for key in ('rms','max','finalRatio','finalError'):
        assert abs(float(r[key])-ref[key])<1e-11*max(1.,abs(ref[key]))
summary=json.loads((p/'evidence/experiment.json').read_text())
assert summary['rk4StrictBest']==best
print(f'Independent scipy matrix exponential plus step-matrix oracle: {len(cases)} cases, {len(rows)} archived rows; max state relative error={max_err:.3g}, max metric rel={max_metric_err:.3g}, RK4 independently best {best}/25')
