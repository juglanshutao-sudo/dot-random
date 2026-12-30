import csv,math
from pathlib import Path
import numpy as np
from scipy.signal import lfilter
p=Path.cwd()
rows=list(csv.DictReader((p/'evidence/paired.csv').open()))
assert len(rows)==144
err=0
wins=[0]*3
for r in rows:
 seed,N,f=int(r['seed']),int(r['N']),float(r['freq'])
 s=seed
 def u():
  global s
  s=(1664525*s+1013904223)%2**32
  return (s+.5)/2**32
 z=np.array([.6*math.sqrt(-2*math.log(u()))*math.cos(2*math.pi*u()) for _ in range(1200)])
 step=np.arange(1200)>=200
 sin=np.sin(np.arange(1200)*2*np.pi*f/100)
 alpha=2/(N+1)
 def both(x):
  sma=np.convolve(x,np.ones(N),'full')[:len(x)]/np.minimum(np.arange(1,len(x)+1),N)
  ema=lfilter([alpha],[1,alpha-1],x,zi=[(1-alpha)*x[0]])[0]
  return sma,ema
 vals=[]
 for x,truth,skip in [(z,np.zeros_like(z),500),(step+z,step,100),(sin+z,sin,500)]:
  vals.extend([np.sqrt(np.mean((y[skip:]-truth[skip:])**2)) for y in both(x)])
 vals.extend([int(np.flatnonzero(y[200:]>=.9-1e-12)[0]) for y in both(step)])
 X=np.column_stack((sin[500:],np.cos(np.arange(500,1200)*2*np.pi*f/100)))
 vals.extend([np.linalg.norm(np.linalg.lstsq(X,y[500:],rcond=None)[0]) for y in both(sin)])
 keys=list(r)[3:]
 for k,v in zip(keys,vals):
  err=max(err,abs(float(r[k])-v))
  assert abs(float(r[k])-v)<1e-9,(r,k,v)
 for i in range(3): wins[i]+=vals[2*i]<vals[2*i+1]
print(len(rows),'rows independently SciPy filter/convolution/lstsq; max error',err,'SMA wins',wins)
