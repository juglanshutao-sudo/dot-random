import numpy as np,json,gzip,hashlib
from scipy.ndimage import convolve
raw=gzip.open('evidence/raw.json.gz','rb').read()
assert hashlib.sha256(raw).hexdigest()==open('evidence/raw-sha256.txt').read().split()[0]
data=json.loads(raw);mx=0
def kernel(s):
 r=int(np.ceil(4*s));x=np.arange(-r,r+1);g=np.exp(-x*x/(2*s*s));g/=g.sum();d=(x*x/s**4-1/s**2)*g;d-=d.sum()*g
 return g,d
for e in data:
 s=e['sigma'];k=e['k'];im=np.asarray(e['image'],dtype=float).reshape(33,33);g,d=kernel(s);g2,_=kernel(s*k)
 lo=convolve(im,s*s*(np.outer(g,d)+np.outer(d,g)),mode='wrap')
 # two different kernel shapes need independent convolution
 dg=(convolve(im,np.outer(g2,g2),mode='wrap')-convolve(im,np.outer(g,g),mode='wrap'))/(k-1)
 for x,key in [(lo,'log'),(dg,'dog')]:
  delta=np.max(np.abs(x-np.array(e[key]).reshape(33,33)));mx=max(mx,delta);assert delta<1e-11
 assert abs(np.sqrt(np.mean((dg-lo)**2))-e['rmse'])<1e-12
print(len(data),'independent direct 2-D convolutions; max error',mx)
