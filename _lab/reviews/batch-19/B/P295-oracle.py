import json,csv,math,numpy as np
from scipy.spatial import cKDTree
rows=json.load(open('evidence/raw.json'));cs=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==36 and len(cs)==72
maxerr=0
for i,r in enumerate(rows):
 n,alpha,seed=r['n'],r['alpha'],r['seed'];rad=alpha/math.sqrt(n);assert rad==r['r']
 for key,radius in [('uniform',0),('disk',rad)]:
  s=seed;points=[];attempts=checks=0
  def rand():
   global s
   s=(1664525*s+1013904223)%2**32;return s/2**32
  while len(points)<n and attempts<10000:
   p=[rand(),rand()];attempts+=1
   if radius and points:
    a=np.array(points);v=a-np.array(p);hit=np.flatnonzero(np.sum(v*v,axis=1)<radius**2)
    checks+=int(hit[0])+1 if len(hit) else len(points)
    if len(hit):continue
   points.append(p)
  a=r[key];assert a['points']==points and a['attempts']==attempts and a['checks']==checks and a['rejected']==attempts-len(points) and a['success']==(len(points)==n)
  tree=cKDTree(points);nn=tree.query(points,k=2)[0][:,1];grid=tree.query([(x/20,y/20) for y in range(21) for x in range(21)])[0]
  for k,v in [('min',min(nn)),('meanNN',np.mean(nn)),('gridMax',max(grid)),('gridMean',np.mean(grid))]:
   err=abs(a[k]-v);maxerr=max(maxerr,float(err));assert err<1e-13
  if radius:assert min(nn)>=radius-1e-15
  c=cs[2*i+(key=='disk')];assert int(c['attempts'])==attempts and int(c['checks'])==checks
print('PASS 36 conditions 72 independently replayed point sets/attempts/first-reject distance tests, SciPy cKDTree NN and 441 grid sample metrics max delta',maxerr)
import subprocess
r=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(M.sample(3,20,2,17)))"]))
assert not r['success'] and r['attempts']==17 and len(r['points'])==1 and r['checks']==16 and r['rejected']==16 and r['min'] is None
print('PASS independent forced budget failure, exactly17 candidates/one accepted')
