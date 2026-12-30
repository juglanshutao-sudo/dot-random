import json,math
from pathlib import Path
import numpy as np
M=2**32-1
def rng(seed):
 a=seed
 while True:
  a=(a+0x6D2B79F5)&M
  t=((a^(a>>15))*(a|1))&M
  t=((t+((t^(t>>7))*(t|61)&M))&M)^t
  yield ((t^(t>>14))&M)/2**32
def sim(seed,m,mode):
 r=rng(seed if mode=='uniform'else seed^0x9e3779b9)
 pts=np.array([next(r)for _ in range(2*m*m)]).reshape((-1,2))
 if mode=='stratified':
  base=np.column_stack((np.arange(m*m)%m,np.arange(m*m)//m));pts=(pts+base)/m
 mask=np.sum(pts**2,axis=1)<=1;hits=int(sum(mask));n=m*m;e=4*hits/n
 return dict(n=n,hits=hits,estimate=e,error=e-math.pi),pts,mask
D=json.loads(Path('evidence/experiment.json').read_text())
assert len(D)==3
total=0
for block in D:
 m=block['m'];rows=block['rows'];assert len(rows)==64
 stats={}
 for mode in ['uniform','stratified']:
  errs=[]
  for row in rows:
   out,pts,mask=sim(row['seed'],m,mode);assert row[mode]==out,(row,out)
   errs.append(out['error']);total+=1
   if row['seed']==0:
    e=block['example'][mode];assert e['points']==[dict(x=float(p[0]),y=float(p[1]),inside=bool(b))for p,b in zip(pts,mask)]
    if mode=='stratified':assert len({tuple(x)for x in np.floor(pts*m).astype(int)})==m*m
  a=sorted(abs(e)for e in errs);expected=dict(rmse=float(np.sqrt(np.mean(np.array(errs)**2))),mae=float(np.mean(a)),p95=a[math.ceil(.95*64)-1],max=a[-1])
  for k,v in expected.items():assert abs(block[mode][k]-v)<1e-14
  stats[mode]=errs
 assert block['wins']==sum(abs(x)<abs(y)for x,y in zip(stats['stratified'],stats['uniform']))
 print('m',m,'wins',block['wins'],'RMSE',block['uniform']['rmse'],block['stratified']['rmse'])
print(total,'raw method-runs independently reproduced Python uint32 RNG geometry, one sample per stratum and summary')
