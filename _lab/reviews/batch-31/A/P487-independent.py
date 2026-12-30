import sys,json,csv,math
from pathlib import Path
import numpy as np
from common import candidate,sha
p=Path(sys.argv[1]).resolve();N=96
def field(k,x,y):
    if k=='ramp':return .1+.4*x+.4*y
    if k=='wave':return .5+.5*np.sin(2*np.pi*x)*np.cos(2*np.pi*y)
    if k=='sharp':return .5+.5*np.tanh(35*(x+.37*y-.7))
    if k=='spot':return np.exp(-120*((x-.48)**2+(y-.57)**2))
    if k=='high':return .5+.5*np.cos(10*np.pi*x)*np.sin(8*np.pi*y)
    if k=='stripe':return (1+np.cos(6*np.pi*(x+.5*y)))/2
def weights(n,coords,cubic):
    # Independent Keys cubic convolution kernel a=-1/2, clipped duplicate endpoint indices.
    u=np.array(coords)*(n-1);W=np.zeros((len(u),n))
    for g in range(-1,n+1):
        v=np.abs(u-g)
        if cubic:
            a=-.5;z=np.where(v<=1,(a+2)*v**3-(a+3)*v**2+1,np.where(v<2,a*v**3-5*a*v**2+8*a*v-4*a,0))
        else:z=np.maximum(0,1-v)
        W[:,max(0,min(n-1,g))]+=z
    return W
def oracle(k,n):
    nodes=np.linspace(0,1,n);X,Y=np.meshgrid(nodes,nodes);g=field(k,X,Y)
    x=(np.arange(N)+.5)/N;X,Y=np.meshgrid(x,x);truth=field(k,X,Y)
    cell=np.minimum(n-2,np.floor(x*(n-1)).astype(int));xx,yy=np.meshgrid(cell,cell)
    four=np.stack([g[yy,xx],g[yy,xx+1],g[yy+1,xx],g[yy+1,xx+1]])
    lo=four.min(axis=0);hi=four.max(axis=0)
    out=dict(g=g,truth=truth)
    for method in ('linear','cubic'):
        W=weights(n,x,method=='cubic');z=W@g@W.T
        exc=np.maximum(0,np.maximum(-z,z-1))
        out[method]=dict(mae=float(np.mean(abs(z-truth))),over=int((exc>1e-10).sum()),localOver=int(((z<lo-1e-10)|(z>hi+1e-10)).sum()),exc=float(exc.max()))
        out[method+'_values']=z
    return out
def verify(r):
    a=oracle(r['id'],r['n']);np.testing.assert_allclose(r['samples'],a['g'].ravel(),rtol=0,atol=1e-13)
    for k in ('linear','cubic'):
        assert r[k]['over']==a[k]['over'] and r[k]['localOver']==a[k]['localOver']
        for m in ('mae','exc'):assert abs(r[k][m]-a[k][m])<1e-12
    return a
if __name__=='__main__':
    R=json.loads((p/'evidence/raw.json').read_text());assert len(R)==18
    assert [(r['id'],r['n']) for r in R]==[(k,n) for k in ('ramp','wave','sharp','spot','high','stripe') for n in (5,9,17)]
    csvs=list(csv.DictReader((p/'evidence/metrics.csv').open()));assert len(csvs)==36
    for i,r in enumerate(R):
        a=verify(r)
        for j,k in enumerate(('linear','cubic')):
            c=csvs[i*2+j];assert c['field']==r['id'] and int(c['n'])==r['n'] and c['method']==k
            for s,m in [('mae','mae'),('outside_unit','over'),('local_overshoot','localOver'),('max_unit_excess','exc')]:assert float(c[s])==r[k][m]
    # Full independent numeric values, not just saved summary statistics.
    actual=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps([(r['id'],r['n']) for r in R])+'.map(x=>M.evaluate(...x))))')
    maxerr=0
    for r,z in zip(R,actual):
        a=oracle(r['id'],r['n'])
        np.testing.assert_allclose(z['truth'],a['truth'].ravel(),rtol=0,atol=1e-13)
        for k in ('linear','cubic'):
            e=np.max(np.abs(z['values'][k]-a[k+'_values'].ravel()));maxerr=max(maxerr,float(e));assert e<1e-12
    diff=[r['cubic']['mae']-r['linear']['mae'] for r in R]
    print('PASS',sha(p),'18 archive node samples, metrics, all reference/reconstructed arrays (497664 values), CSV, independent Keys kernel matrices; max pixel error',maxerr,'cubic smaller/tie/larger',sum(v< -1e-12 for v in diff),sum(abs(v)<=1e-12 for v in diff),sum(v>1e-12 for v in diff))
