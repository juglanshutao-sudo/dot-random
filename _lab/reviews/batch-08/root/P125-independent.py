import json,math,sys
from pathlib import Path
p=Path(sys.argv[1]);blocks=json.loads((p/'evidence/experiment.json').read_text());assert len(blocks)==3
MASK=2**32-1
def rng(seed):
 while True:
  seed=(seed+0x6d2b79f5)&MASK
  t=((seed^(seed>>15))*(1|seed))&MASK
  t=((t+((t^(t>>7))*(61|t)&MASK))&MASK)^t
  yield (t^(t>>14))/2**32
def sample(seed,m,mode):
 r=rng(seed if mode=='uniform' else seed^0x9e3779b9)
 points=[]
 for i in range(m*m):
  x,y=next(r),next(r)
  if mode=='stratified':x=(i%m+x)/m;y=(i//m+y)/m
  points.append((x,y,x*x+y*y<=1))
 return points
mx=0;count=0
for b in blocks:
 m=b['m'];assert len(b['rows'])==64
 errs={mode:[] for mode in ('uniform','stratified')}
 for row in b['rows']:
  for mode in errs:
   pts=sample(row['seed'],m,mode);hits=sum(x[2] for x in pts);est=4*hits/(m*m);e=est-math.pi
   v=row[mode];assert v['n']==m*m and v['hits']==hits and v['estimate']==est and v['error']==e
   if row['seed']==0:
    for a,(x,y,inside) in zip(b['example'][mode]['points'],pts):assert a=={'x':x,'y':y,'inside':inside}
   errs[mode].append(e)
  count+=1
 for mode,v in errs.items():
  ab=sorted(map(abs,v));stats={'rmse':math.sqrt(math.fsum(x*x for x in v)/64),'mae':math.fsum(ab)/64,'p95':ab[math.ceil(.95*64)-1],'max':ab[-1]}
  for k,val in stats.items():
   mx=max(mx,abs(b[mode][k]-val));assert abs(b[mode][k]-val)<1e-14
 wins=sum(abs(a)>abs(c) for a,c in zip(errs['uniform'],errs['stratified']));assert wins==b['wins']
 print('m',m,'uniform/stratified RMSE',b['uniform']['rmse'],b['stratified']['rmse'],'wins',wins,'/64')
print(count,'paired rows, independent PRNG coordinates, counts and statistics verified; max discrepancy',mx)
