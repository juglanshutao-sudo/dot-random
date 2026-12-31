from common import *
import numpy as np,gzip,math
from scipy.fft import dctn,idctn
p=Path(sys.argv[1]).resolve(); assert sha(p)=='9083c01c21c052d563448e7ca9713b5fe65729405dc3bc51b3eaff2446bb4cff'
def reference_field(n,k):
    x,y=np.meshgrid((np.arange(n)+.5)/n,(np.arange(n)+.5)/n)
    return [.5+.22*np.cos(2*np.pi*x)+.15*np.cos(np.pi*y),np.where(x<.5,np.where(y<.5,.85,.2),np.where(y<.5,.15,.65)),np.where(x+y<.9,.85,.15),.5+.24*np.sin(2*np.pi*(3*x+2*y))+.17*np.cos(2*np.pi*5*y)][k]
def haar(n):
    # Construct basis by applying recursive averaging to each unit vector.
    H=[]
    for v in np.eye(n):
        out=[]
        while len(v)>1:
            out.insert(0,(v[::2]-v[1::2])/np.sqrt(2))
            v=(v[::2]+v[1::2])/np.sqrt(2)
        H.append(np.concatenate([v,*out]))
    return np.stack(H,axis=1)
def check(z,field):
    n=z['n'];a=field.reshape(n,n);c=np.array(z['c']).reshape(n,n);s=np.array(z['s']).reshape(n,n)
    if z['t']=='dct': ref=dctn(a,norm='ortho');r=idctn(s,norm='ortho')
    else:
        H=haar(n);assert np.max(abs(H@H.T-np.eye(n)))<1e-12
        ref=H@a@H.T;r=H.T@s@H
    delta=max(np.max(abs(c-ref)),np.max(abs(np.array(z['r']).reshape(n,n)-r)))
    assert delta<1e-11
    assert np.max(abs(np.where(s!=0,c,0)-s))<1e-11
    assert np.count_nonzero(s)<=z['k']
    assert abs(np.sum(s*s)-np.sum(np.sort(ref.ravel()**2)[-z['k']:]))<1e-9
    mse=np.mean((r-a)**2);mae=np.mean(abs(r-a));energy=np.sum(s*s)/np.sum(a*a)
    assert abs(mse-z['mse'])<1e-12 and abs(mae-z['mae'])<1e-12 and abs(energy-z['energy'])<1e-12
    assert abs(mse-(np.sum(a*a)-np.sum(s*s))/n**2)<1e-12
    if mse>1e-20:assert abs(z['psnr']+10*np.log10(mse))<1e-8
    return delta,r
def tests():
    raw=json.load(gzip.open(p/'evidence/raw.json.gz'))
    rng=np.random.default_rng(679)
    cases=[]
    for n in (8,16,32):
        for k in (1,7,n*n):
            a=rng.random((n,n)).ravel().tolist()
            for t in ('dct','haar'):cases.append([a,n,t,k])
    result=candidate(p,'const G=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(c=>({n:c[1],t:c[2],k:c[3],...G.run(...c)}))))')
    errors=[]
    for z in raw:
        field=reference_field(z['n'],z['kind']);assert np.max(abs(field.ravel()-z['a']))<1e-13
        errors.append(check(z,field)[0])
    for z,c in zip(result,cases):errors.append(check(z,np.asarray(c[0]))[0])
    print('PASS',len(raw),'archive +',len(cases),'new; max coeff/recon',max(errors),'Parseval, top-energy optimal budget, MAE/MSE/PSNR')
if __name__=='__main__':tests()
