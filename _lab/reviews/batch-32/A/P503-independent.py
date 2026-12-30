import sys,json,csv,math
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from numpy.polynomial.legendre import leggauss
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def signed(a):return .5*float(np.sum(a[:,0]*np.roll(a[:,1],-1)-a[:,1]*np.roll(a[:,0],-1)))
def curve(P):
    c=np.vstack((P[-1],P,P[0]));return BSpline(np.arange(len(c)+3,dtype=float),c,2)
def reference(P):
    z=curve(P);t=2+np.arange(len(P)*32)/32
    nodes,w=leggauss(3);area=0.
    for i in range(len(P)):
        x=2+i+(nodes+1)/2;q=z(x);d=z.derivative()(x)
        area+=.25*np.sum(w*(q[:,0]*d[:,1]-q[:,1]*d[:,0]))
    return z(t),abs(area)
def directed(A,B):
    U=B;V=np.roll(B,-1,axis=0)-U
    z=A[:,None,:]-U[None,:,:];den=(V**2).sum(axis=1)
    t=np.divide((z*V[None,:,:]).sum(axis=2),den[None,:],out=np.zeros((len(A),len(B))),where=den[None,:]>0)
    q=z-np.clip(t,0,1)[:,:,None]*V[None,:,:]
    return float(np.sqrt(np.max(np.min((q*q).sum(axis=2),axis=1))))
def oracle(P,n):
    P=np.array(P,dtype=float);ref,A=reference(P);q=P.copy()
    for k in range(n):
        r=np.roll(q,-1,axis=0);q=np.stack((.75*q+.25*r,.25*q+.75*r),axis=1).reshape((-1,2))
    a=abs(signed(q));g1=directed(ref,q);g2=directed(q,ref)
    return dict(poly=q,ref=ref,area=a,target=A,err=abs(a-A),gap1=g1,gap2=g2,gap=max(g1,g2),vertices=len(q))
if __name__=='__main__':
    raw=json.loads((p/'evidence/raw.json').read_text());assert len(raw)==8
    csvs=list(csv.DictReader((p/'evidence/metrics.csv').open()));assert len(csvs)==56
    for i,r in enumerate(raw):
        assert len(r['rows'])==7
        for j,z in enumerate(r['rows']):
            a=oracle(r['p'],j);assert z['n']==j and z['vertices']==a['vertices']
            for k in ('area','target','err','gap1','gap2','gap'):assert abs(z[k]-a[k])<1e-12
            c=csvs[i*7+j];exp=dict(case=i,iteration=j,vertices=z['vertices'],polygon_area=z['area'],spline_area=z['target'],abs_area_error=z['err'],reference_to_poly_max=z['gap1'],poly_to_reference_max=z['gap2'],proxy=z['gap'])
            assert all(float(c[k])==v for k,v in exp.items())
    cases=[(r['p'],n) for r in raw for n in (0,3,6)]
    data=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>M.measure(...x))))')
    for (P,n),r in zip(cases,data):
        a=oracle(P,n)
        np.testing.assert_allclose(r['poly'],a['poly'],rtol=0,atol=2e-14)
        np.testing.assert_allclose(r['ref'],a['ref'],rtol=0,atol=2e-14)
        for k in ('area','target','err','gap1','gap2','gap'):assert abs(r[k]-a[k])<1e-12
    print('PASS',sha(p),'56 archived/CSV rows,24 full curve coordinate cases, independent scipy BSpline/3-node Gauss area, vectorized segment-distance proxy and Chaikin weights')
