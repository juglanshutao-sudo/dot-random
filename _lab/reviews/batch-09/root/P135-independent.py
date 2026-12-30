from pathlib import Path
import json,sys,numpy as np
from scipy.ndimage import minimum_filter,maximum_filter
rows=json.loads((Path(sys.argv[1])/'evidence/experiment.json').read_text())['rows'];assert len(rows)==288
def input_mask(seed,kind):
 s=seed
 def rng():
  nonlocal s
  s=(1664525*s+1013904223)%2**32
  return s/2**32
 cx,cy,r=5+21*rng(),4+15*rng(),4+6*rng()
 random=np.array([rng() for _ in range(768)]).reshape(24,32)
 y,x=np.mgrid[:24,:32]
 return [random<.38,((x-cx)**2+(y-cy)**2<r*r)|((x<4)&(y<10)),((x%9<4)&(y%7<5))|(random<.04)][kind].astype(int)
for q in rows:
 a=input_mask(q['seed'],q['kind']);f=minimum_filter if q['op']=='erode' else maximum_filter;k=q['k'];pad=q['pad'];d=f(a,size=k,mode='constant',cval=pad);s=f(f(a,size=(1,k),mode='constant',cval=pad),size=(k,1),mode='constant',cval=pad)
 assert int(a.sum())==q['inputOn'] and int(d.sum())==q['oneA'] and int(s.sum())==q['oneB']
 assert np.array_equal(d,s) and q['dif']==0
 assert q['directCount']==768*k*k and q['separableCount']==1536*k
print('288 independent scipy min/max cases, 221184 compared pixels, 0 differences; all counts verified')
