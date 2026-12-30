from pathlib import Path
import csv,sys,math,statistics
p=Path(sys.argv[1]);rows=list(csv.DictReader((p/'evidence/grid.csv').open()));assert len(rows)==192
wins={0:0,1:0};maxerr=0
for r in rows:
 seed,k,amp=int(r['seed']),int(r['k']),int(r['amp']);s=seed
 def rng():
  global s;s=(1664525*s+1013904223)%2**32;return s/2**32
 xy=[[x,2+1.5*x+0.6*(rng()-0.5)] for x in range(21)]
 indices=list(range(21))
 if r['loc']=='spread':
  for i in range(20,0,-1):j=int(rng()*(i+1));indices[j],indices[i]=indices[i],indices[j]
  indices=indices[:k]
 else:indices=list(range(20,20-k,-1))
 for i in indices:xy[i][1]+=amp
 # OLS from pairwise cross products rather than mean-centered author formula.
 d=[(b[0]-a[0],b[1]-a[1]) for i,a in enumerate(xy) for b in xy[i+1:]]
 ols=sum(dx*dy for dx,dy in d)/sum(dx*dx for dx,dy in d);ob=statistics.mean(y-ols*x for x,y in xy)
 sen=statistics.median(dy/dx for dx,dy in d if dx);sb=statistics.median(y-sen*x for x,y in xy)
 def err(m,b):return math.sqrt(sum((m*x/2+b-(2+1.5*x/2))**2 for x in range(41))/41)
 expected={'olsSlope':ols,'senSlope':sen,'olsTruth':err(ols,ob),'senTruth':err(sen,sb),'olsTrain':math.sqrt(sum((y-ob-ols*x)**2 for x,y in xy)/21),'senTrain':math.sqrt(sum((y-sb-sen*x)**2 for x,y in xy)/21)}
 for name,val in expected.items():
  delta=abs(float(r[name])-val);maxerr=max(maxerr,delta);assert delta<1e-11,(r,name,val)
 assert r['outliers']==';'.join(str(i) for i in sorted(indices));wins[int(k>0)]+=expected['senTruth']<expected['olsTruth']
assert wins=={0:16,1:144};print('Independent pairwise OLS/median fit reconstructed 192 recorded cases; max delta',maxerr,'clean wins16/48, contaminated144/144')
