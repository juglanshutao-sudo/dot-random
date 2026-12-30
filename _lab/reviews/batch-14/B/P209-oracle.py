import json,csv,numpy as np,gzip
from pathlib import Path
rows=json.load(open('evidence/experiment.json') if Path('evidence/experiment.json').exists() else gzip.open('evidence/experiment.json.gz','rt'))
csvrows=list(csv.DictReader(open('evidence/experiment.csv')))
assert len(rows)==len(csvrows)==64
merr=0.; frames=0; rqi=0; maxangle=0.; skipped=0
for r,c in zip(rows,csvrows):
    gap=r['gap'];Q=np.eye(3)
    v=np.arange(1,4)
    if r['kind']=='rotated':Q-=2*np.outer(v,v)/14
    lamb=np.array([1,1-gap,.1]);A=Q@np.diag(lamb)@Q.T
    assert np.allclose(A,r['A'],atol=1e-15,rtol=0)
    assert np.allclose(Q,r['Q'],atol=1e-15,rtol=0)
    x0=Q@np.array(r['coeff']);x0/=np.linalg.norm(x0)
    assert np.allclose(x0,r['trace'][0]['x'],atol=1e-15,rtol=0)
    t=r['trace'];assert len(t)==t[-1]['k']+1 and r['last']==t[-1]
    for i,z in enumerate(t):
        x=np.array(z['x']); assert z['k']==i
        assert abs(np.linalg.norm(x)-1)<1e-14
        ax=A@x;rho=x@ax;res=np.linalg.norm(ax-rho*x)
        merr=max(merr,abs(res-z['residual']),abs(rho-z['rho']))
        assert abs(res-z['residual'])<2e-15 and abs(rho-z['rho'])<2e-15
        assert np.allclose(Q.T@x,z['components'],atol=1e-15,rtol=0)
        assert i==len(t)-1 or z['residual']>r['tol']
        if i+1<len(t):
            nx=np.array(t[i+1]['x'])
            if r['method']=='power': assert np.linalg.norm(nx-ax/np.linalg.norm(ax))<1e-14
            else:
                # verify normalized shifted-system direction algebraically; compare
                # independent eigenspace inverse when distance to pole safely resolvable.
                d=lamb-z['rho'];shift=A-z['rho']*np.eye(3)
                projected=shift@nx; perp=np.linalg.norm(projected-np.dot(projected,x)*x)
                assert perp<3e-14
                if min(abs(d))>1e-10:
                    y=Q@((Q.T@x)/d);y/=np.linalg.norm(y)
                    angle=min(np.linalg.norm(y-nx),np.linalg.norm(y+nx));maxangle=max(maxangle,angle);assert angle<1e-5
                    rqi+=1
                else:skipped+=1
        frames+=1
    z=t[-1]
    if r['status']=='converged':assert z['residual']<=r['tol']
    elif r['status']=='cap':assert z['k']==r['cap'] and z['residual']>r['tol']
    elif r['status']=='singular':assert min(abs(lamb-z['rho']))<5e-14 and z['residual']>r['tol']
    else:raise AssertionError(r['status'])
    nearest=min(lamb,key=lambda v:abs(v-z['rho']))
    assert r['nearest']==nearest and abs(r['lambdaError']-abs(nearest-z['rho']))<1e-15
    assert c['status']==r['status'] and int(c['steps'])==z['k'] and float(c['nearest'])==nearest
print('PASS 64 trajectories',frames,'states, eigen oracle max metrics delta',merr,'RQI reliable independent inverse directions',rqi,'max angle-vector delta',maxangle,'near pole algebra-only',skipped)
