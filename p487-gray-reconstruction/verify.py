import json,numpy as np
raw=json.load(open('evidence/raw.json'));N=96
def f(k,x,y):
 if k=='ramp':return .1+.4*x+.4*y
 if k=='wave':return .5+.5*np.sin(2*np.pi*x)*np.cos(2*np.pi*y)
 if k=='sharp':return .5+.5*np.tanh(35*(x+.37*y-.7))
 if k=='spot':return np.exp(-120*((x-.48)**2+(y-.57)**2))
 if k=='high':return .5+.5*np.cos(10*np.pi*x)*np.sin(8*np.pi*y)
 return (1+np.cos(6*np.pi*(x+.5*y)))/2
for row in raw:
 n=row['n'];v=(np.arange(N)+.5)/N;X,Y=np.meshgrid(v,v);truth=f(row['id'],X,Y);a=np.linspace(0,1,n);xx,yy=np.meshgrid(a,a);g=f(row['id'],xx,yy);np.testing.assert_allclose(g.ravel(),row['samples'],rtol=0,atol=2e-14)
 u=v*(n-1);j=np.floor(u).astype(int);t=u-j
 # Independent convolution kernel, Keys parameter a=-1/2, compare tensor product matrix.
 def kernel(x):
  x=np.abs(x);return np.where(x<=1,1.5*x**3-2.5*x**2+1,np.where(x<2,-.5*x**3+2.5*x**2-4*x+2,0))
 allidx=np.arange(-1,n+1);Z=np.zeros((N,n));W=np.zeros((N,n))
 for p,i in enumerate(allidx):
  k=np.clip(i,0,n-1);Z[:,k]+=kernel(u-i);W[:,k]+=np.maximum(0,1-np.abs(u-i))
 corners=np.stack([g[j[:,None],j[None,:]],g[j[:,None],j[None,:]+1],g[j[:,None]+1,j[None,:]],g[j[:,None]+1,j[None,:]+1]])
 for method,A in [('linear',W),('cubic',Z)]:
  q=A@g@A.T;s=row[method];err=np.abs(q-truth).mean();off=np.maximum(0,np.maximum(-q,q-1))
  local=int(np.count_nonzero((q<corners.min(axis=0)-1e-10)|(q>corners.max(axis=0)+1e-10)))
  assert abs(err-s['mae'])<1e-12 and abs(off.max()-s['exc'])<1e-12
  assert int(np.count_nonzero(off>1e-10))==s['over'] and local==s['localOver']
d=[x['cubic']['mae']-x['linear']['mae'] for x in raw]
print('cubic MAE lower/equal/higher',sum(x<-1e-12 for x in d),sum(abs(x)<=1e-12 for x in d),sum(x>1e-12 for x in d))
print('global cubic overrun cases',sum(x['cubic']['over']>0 for x in raw),'local',sum(x['cubic']['localOver']>0 for x in raw))
for x in raw:
 if x['cubic']['mae']>x['linear']['mae']+1e-12: print('counterexample',x['id'],x['n'],x['linear']['mae'],x['cubic']['mae'])
print('PASS 18 configurations x 9216 points x 2 methods independent numpy matrix convolution and analytic truth')
