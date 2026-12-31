from common import *
import numpy as np,gzip,math
from scipy.optimize import brentq
p=Path(sys.argv[1]).resolve(); assert sha(p)=='2cc96d330e278447766c4b5ed4d5454367da4a9e0a79ea8e3f5f175af50caa81'
def field(n,k):
    y,x=np.indices((n,n))
    return [((x==int(n*.4))&(y==int(n*.55))).astype(float),np.where(x<n*.48,.9,.1),np.where(((x//4+y//4)%2)==1,.85,.15),.5+.25*np.cos(2*np.pi*x/n)+.2*np.sin(6*np.pi*y/n)][k]
def ref(a,r):
    n=a.shape[0];target=r*(r+1);R=math.ceil(4*math.sqrt(target));x=np.arange(-R,R+1)
    def f(s):
        v=np.exp(-x*x/(2*s*s));v/=v.sum();return v,np.dot(v,x*x)
    sigma=brentq(lambda s:f(s)[1]-target,.01,4*math.sqrt(target),xtol=1e-13)
    w,_=f(sigma)
    def frequency(weights):
        v=np.zeros(n);m=len(weights)//2
        for i,z in enumerate(weights):v[(i-m)%n]+=z
        return np.fft.fft(v)
    G=frequency(w);B=frequency(np.ones(2*r+1)/(2*r+1))**3;A=np.fft.fft2(a)
    g=np.fft.ifft2(A*np.outer(G,G)).real;b=np.fft.ifft2(A*np.outer(B,B)).real
    return g,b,w,sigma
def check(z,a):
    r=z['r'];n=z['n'];g,b,w,s=ref(a,r);e=abs(g-b)
    error=max(np.max(abs(g.ravel()-z['gaussian'])),np.max(abs(b.ravel()-z['box'])),np.max(abs(w-z['k']['weights'])),abs(s-z['k']['sigma']))
    assert error<1e-10
    assert max(abs(e.mean()-z['mae']),abs(e.max()-z['max']),abs(np.mean(e*e)-z['mse']))<1e-11
    assert abs(z['k']['variance']-r*(r+1))<1e-10
    assert abs(g.sum()-a.sum())<1e-10 and abs(b.sum()-a.sum())<1e-10
    assert z['gaussianMAC']==2*n*n*len(w) and z['boxAdds']==6*n*((2*r+1)+2*(n-1)) and z['boxDiv']==6*n*n
    return error,g,b
def tests():
    raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes())
    expected=(p/'evidence/raw-sha256.txt').read_text().split()[0];assert hashlib.sha256(raw).hexdigest()==expected
    data=json.loads(raw);rng=np.random.default_rng(695);cases=[];errs=[]
    for z in data:
        a=field(z['n'],z['kind']);assert np.max(abs(a.ravel()-z['a']))<1e-12
        errs.append(check(z,a)[0])
    for n in (16,32,64):
        for r in range(1,5):cases.append((rng.random((n,n)).ravel().tolist(),n,r))
    result=candidate(p,'const C=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(c=>({n:c[1],r:c[2],...C.run(...c)}))))')
    for z,c in zip(result,cases):errs.append(check(z,np.array(c[0]).reshape(c[1],c[1]))[0])
    print('PASS',len(data),'archive+',len(cases),'new random FFT cyclic-convolution and optimized variance kernels; max diff',max(errs))
if __name__=='__main__':tests()
