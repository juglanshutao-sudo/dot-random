import numpy as np,json,subprocess
from scipy.interpolate import PchipInterpolator
from pathlib import Path
def natural(x,y,xx):
 x,y,xx=map(np.asarray,(x,y,xx));n=len(x)-1;h=np.diff(x)
 # Solve directly for all 4n local coefficients, collocation + C1/C2 + natural boundaries.
 A=[];b=[]
 def row(i,v):
  a=np.zeros(4*n);a[4*i:4*i+4]=v;return a
 for i,H in enumerate(h):
  A.extend([row(i,[1,0,0,0]),row(i,[1,H,H**2,H**3])]);b.extend([y[i],y[i+1]])
 for i in range(n-1):
  H=h[i];A.extend([row(i,[0,1,2*H,3*H**2])-row(i+1,[0,1,0,0]),row(i,[0,0,2,6*H])-row(i+1,[0,0,2,0])]);b.extend([0,0])
 A.extend([row(0,[0,0,2,0]),row(n-1,[0,0,2,6*h[-1]])]);b.extend([0,0])
 coef=np.linalg.solve(A,b).reshape(n,4)
 ix=np.clip(np.searchsorted(x,xx,side='right')-1,0,n-1);u=xx-x[ix]
 return np.sum(coef[ix]*np.array([u**i for i in range(4)]).T,axis=1)
def check(x,y,s):
 s=np.array(s);ref=np.column_stack([natural(x,y,s[:,1]),PchipInterpolator(x,y)(s[:,1])])
 assert np.max(abs(ref-s[:,2:]))<1e-9
 # All archive datasets monotone; validate each sampled interval bound and monotonicity incl exact node.
 for i in range(len(x)-1):
  t=s[s[:,0]==i]
  if len(t):
   assert np.all((t[:,3]>=min(y[i:i+2])-1e-10)&(t[:,3]<=max(y[i:i+2])+1e-10))
   assert np.all(np.diff(t[:,3])*(1 if y[i+1]>=y[i] else -1)>=-1e-10)
 return np.max(abs(ref-s[:,2:]))
if __name__=='__main__':
 r=json.loads(Path('evidence/raw.json').read_text())
 print('PASS',len(r),'archives,',sum(len(a['samples']) for a in r),'samples; independent direct 4n polynomial constraints and SciPy PCHIP; max error',max(check(a['x'],a['y'],a['samples']) for a in r))
