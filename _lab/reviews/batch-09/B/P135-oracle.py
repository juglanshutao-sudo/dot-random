import json,math
from pathlib import Path
import numpy as np
from scipy.ndimage import binary_erosion,binary_dilation
rows=json.loads(Path('evidence/experiment.json').read_text())['rows'];assert len(rows)==288
def mask(seed,kind):
 def rng(s):
  while True:
   s=(1664525*s+1013904223)%2**32;yield s/2**32
 r=rng(seed);cx=5+next(r)*21;cy=4+next(r)*15;rad=4+next(r)*6
 v=np.array([next(r)for i in range(768)]).reshape((24,32));y,x=np.indices(v.shape)
 return (v<.38)if kind==0 else (x-cx)**2+(y-cy)**2<rad**2 if kind==1 else ((x%9<4)&(y%7<5))|(v<.04)
for row in rows:
 a=mask(row['seed'],row['kind'])
 if row['kind']==1:
  Y,X=np.indices(a.shape);a|=(X<4)&(Y<10)
 k,rowop,pad=row['k'],row['op'],row['pad'];fn=binary_erosion if rowop=='erode'else binary_dilation
 x=fn(a,structure=np.ones((k,k),bool),border_value=pad)
 y=fn(fn(a,structure=np.ones((1,k),bool),border_value=pad),structure=np.ones((k,1),bool),border_value=pad)
 assert row['inputOn']==a.sum()and row['directCount']==768*k*k and row['separableCount']==768*2*k
 assert row['oneA']==x.sum()and row['oneB']==y.sum()and row['dif']==np.count_nonzero(x!=y)==0
print(len(rows),'all morphology rows independently SciPy binary morphology direct/separable; 221184 pixel comparisons identical; border 0/1; counts exact')
