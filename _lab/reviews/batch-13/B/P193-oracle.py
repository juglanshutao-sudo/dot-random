import json,csv, numpy as np
from pathlib import Path
rows=list(csv.DictReader(open('evidence/experiment.csv')))
raw=json.load(open('evidence/experiment.json'))
assert len(rows)==32 and len(raw)==16
ld=np.longdouble
max_abs=0;max_rel=0
for r in raw:
    n=r['n']; f=r['name']; fun=(lambda x:1/(1+25*x*x)) if f=='runge' else np.exp
    for mode in ('uniform','cheb'):
        d=r[mode]; xy=np.array(d['nodes'],dtype=ld); x,y=xy.T
        ideal=np.linspace(-1,1,n+1,dtype=ld) if mode=='uniform' else -np.cos(np.arange(n+1,dtype=ld)*np.arccos(ld(-1))/n)
        assert np.max(abs(ideal-x))<1e-15
        assert np.max(abs(fun(x)-y))<1e-15
        # independent Newton divided differences and nested evaluation
        coeff=y.copy()
        for i in range(1,n+1):
            coeff[i:]=(coeff[i:]-coeff[i-1:-1])/(x[i:]-x[:-i])
        s=d['samples']; t=np.array([z['x'] for z in s],dtype=ld)
        assert len(t)==2001 and np.max(abs(t-np.linspace(-1,1,2001,dtype=ld)))<1e-15
        y0=fun(t)
        v=np.full_like(t,coeff[-1])
        for i in range(n-1,-1,-1): v=coeff[i]+(t-x[i])*v
        p=np.array([z['p'] for z in s],dtype=ld)
        yy=np.array([z['y'] for z in s],dtype=ld)
        e=np.abs(p-yy)
        assert np.max(abs(yy-y0))<1e-15
        assert np.max(abs(e-np.array([z['e'] for z in s],dtype=ld)))<1e-12
        assert abs(np.max(e)-d['max'])<1e-12
        assert abs(np.sqrt(np.mean(e*e))-d['rms'])<1e-12
        delta=np.max(abs(p-v))
        rel=np.max(abs(p-v)/np.maximum(1,abs(v)))
        max_abs=max(max_abs,float(delta));max_rel=max(max_rel,float(rel))
        print(f,n,mode,'newton max abs',float(delta),'relative to max(1,abs Newton)',float(rel))
        assert rel<5e-7
        row=next(z for z in rows if z['function']==f and int(z['degree'])==n and z['nodes']==mode)
        assert float(row['max'])==d['max'] and float(row['rms'])==d['rms']
print('PASS 32 runs,64032 samples independently Newton evaluated; max abs',max_abs,'maximum scaled delta',max_rel)
