from pathlib import Path
import numpy as np,json,csv,collections,math
R=json.loads(Path('evidence/raw.json').read_text());rows=list(csv.DictReader(Path('evidence/metrics.csv').open()));assert len(R)==18 and len(rows)==36
def field(k,x,y):
 if k=='ramp':return .1+.4*x+.4*y
 if k=='wave':return .5+.5*np.sin(2*np.pi*x)*np.cos(2*np.pi*y)
 if k=='sharp':return .5+.5*np.tanh(35*(x+.37*y-.7))
 if k=='spot':return np.exp(-120*((x-.48)**2+(y-.57)**2))
 if k=='high':return .5+.5*np.cos(10*np.pi*x)*np.sin(8*np.pi*y)
 if k=='stripe':return (1+np.cos(6*np.pi*(x+.5*y)))/2
 raise ValueError(k)
def cw(t):return np.array([-.5*t+t*t-.5*t**3,1-2.5*t*t+1.5*t**3,.5*t+2*t*t-1.5*t**3,-.5*t*t+.5*t**3])
stats=collections.Counter()
for z in R:
 n=z['n'];k=z['id'];xs,ys=np.meshgrid(np.arange(n)/(n-1),np.arange(n)/(n-1));g=field(k,xs,ys);assert np.max(abs(g.ravel()-z['samples']))<2e-14
 X,Y=np.meshgrid((np.arange(96)+.5)/96,(np.arange(96)+.5)/96)
 U=X*(n-1);V=Y*(n-1);I=np.floor(U).astype(int);J=np.floor(V).astype(int);s=U-I;t=V-J
 truth=field(k,X,Y)
 corners=np.array([g[J,I],g[J,I+1],g[J+1,I],g[J+1,I+1]])
 lin=np.sum(corners*np.array([(1-s)*(1-t),s*(1-t),(1-s)*t,s*t]),axis=0)
 wx,wy=cw(s),cw(t);cub=np.zeros_like(X)
 for i in range(4):
  for j in range(4):cub+=wx[i]*wy[j]*g[np.clip(J+j-1,0,n-1),np.clip(I+i-1,0,n-1)]
 for mode,M in [('linear',lin),('cubic',cub)]:
  off=np.maximum(0,np.maximum(-M,M-1));m=dict(mae=float(np.mean(abs(M-truth))),over=int((off>1e-10).sum()),localOver=int(((M<corners.min(axis=0)-1e-10)|(M>corners.max(axis=0)+1e-10)).sum()),exc=float(off.max()))
  for key,v in m.items():assert abs(z[mode][key]-v)<2e-12,(k,n,mode,key,z[mode],m)
  row=rows.pop(0);assert row['field']==k and int(row['n'])==n and row['method']==mode
  for key,v in [('mae',m['mae']),('outside_unit',m['over']),('local_overshoot',m['localOver']),('max_unit_excess',m['exc'])]:assert abs(float(row[key])-v)<2e-12
 d=z['linear']['mae']-z['cubic']['mae'];stats['tie'if abs(d)<1e-12 else 'cubic'if d>0 else 'linear']+=1
assert not rows
print('PASS 18 fields/grids x2, independent vectorized tensor-product Catmull-Rom basis and bilinear interpolation across all 331,776 evaluation pixels, exact MAE/local+unit overshoot/max excess and CSV parity',dict(stats))
