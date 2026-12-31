import numpy as np,json,gzip,hashlib,math
from scipy.optimize import brentq
from scipy.ndimage import convolve1d
def field(n,k):
 Y,X=np.indices((n,n));return [((X==int(n*.4))&(Y==int(n*.55))).astype(float),np.where(X<n*.48,.9,.1),np.where(((X//4+Y//4)%2)!=0,.85,.15),.5+.25*np.cos(2*np.pi*X/n)+.2*np.sin(6*np.pi*Y/n)][k]
def ref(a,n,r):
 a=np.asarray(a,float).reshape(n,n);target=r*(r+1);R=math.ceil(4*math.sqrt(target));x=np.arange(-R,R+1)
 def weight(s):
  v=np.exp(-x*x/(2*s*s));return v/v.sum()
 sigma=brentq(lambda s:float(weight(s)@(x*x))-target,.01,4*math.sqrt(target),xtol=1e-13);w=weight(sigma)
 # collapse repeated box filters into one exact kernel, circular convolutions native SciPy.
 b=np.ones(2*r+1)/(2*r+1);triple=np.convolve(np.convolve(b,b),b)
 G=convolve1d(convolve1d(a,w,axis=1,mode='wrap'),w,axis=0,mode='wrap')
 B=convolve1d(convolve1d(a,triple,axis=1,mode='wrap'),triple,axis=0,mode='wrap')
 diff=abs(G-B)
 return dict(k=dict(weights=w.tolist(),variance=float(w@(x*x)),sigma=sigma,R=R),gaussian=G.ravel().tolist(),box=B.ravel().tolist(),mae=float(diff.mean()),max=float(diff.max()),mse=float(np.mean(diff**2)),gaussianMAC=2*n*n*len(w),boxAdds=6*n*((2*r+1)+2*(n-1)),boxDiv=6*n*n)
def check(z):
 n,k,r=z['n'],z['kind'],z['r'];A=field(n,k).ravel();assert np.allclose(A,z['a'],atol=1e-14);v=ref(A,n,r)
 for key in ['gaussian','box','mae','max','mse','gaussianMAC','boxAdds','boxDiv']:assert np.allclose(v[key],z[key],atol=1e-11,rtol=1e-11),(key,n,k,r)
 for key in ['weights','variance','sigma','R']:assert np.allclose(v['k'][key],z['k'][key],atol=1e-11,rtol=1e-11)
if __name__=='__main__':
 from pathlib import Path
 raw=gzip.open('evidence/raw.json.gz','rb').read();p=Path('evidence/raw-sha256.txt')
 if p.exists():assert hashlib.sha256(raw).hexdigest()==p.read_text().split()[0]
 a=json.loads(raw);assert len(a)==48
 for z in a:check(z)
 print('PASS 48 entire archived filter outputs; independent Brent root for matched variance and SciPy circular convolution with independently collapsed triple box kernel, all pixels/ops/error metrics')
