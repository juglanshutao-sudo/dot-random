import sys,json,csv,subprocess,math
from pathlib import Path
from itertools import combinations
import numpy as np
from scipy.stats import theilslopes
p=Path(sys.argv[1]).resolve()
def synthetic(row):
 s=int(row['seed']);k=int(row['k']);amp=float(row['amp']);loc=row['loc']
 def rnd():
  nonlocal s
  s=(1664525*s+1013904223)%2**32
  return s/2**32
 points=[[x,2+1.5*x+.6*(rnd()-.5)] for x in range(21)]
 if loc=='end':ids=list(range(20,20-k,-1))
 else:
  ids=list(range(21))
  for i in range(20,0,-1):
   j=int(rnd()*(i+1));ids[i],ids[j]=ids[j],ids[i]
  ids=ids[:k]
 for i in ids:points[i][1]+=amp
 return points,sorted(ids)
def fit(points):
 data=np.array(points);x,y=data[:,0],data[:,1]
 # Center x independently and solve QR / least squares against centered x.
 c=float(np.mean(x));coef=np.linalg.lstsq(np.column_stack([x-c,np.ones(len(x))]),y,rcond=None)[0]
 ols=(coef[0],coef[1]-coef[0]*c)
 robust=theilslopes(y,x,method='joint')
 return ols,(robust.slope,robust.intercept)
def truth_rmse(s,b):
 x=np.linspace(0,20,41)
 return float(np.sqrt(np.mean((x*s+b-(2+1.5*x))**2)))
archive=list(csv.DictReader((p/'evidence/grid.csv').open()))
assert len(archive)==192
wins=cleanwins=0;worst=0
for row in archive:
 points,ids=synthetic(row)
 a,b=fit(points)
 x,y=np.array(points).T
 expected={
 'olsTruth':truth_rmse(*a),'senTruth':truth_rmse(*b),
 'olsSlope':a[0],'senSlope':b[0],
 'olsTrain':np.sqrt(np.mean((y-(a[0]*x+a[1]))**2)),
 'senTrain':np.sqrt(np.mean((y-(b[0]*x+b[1]))**2)),
 }
 assert ';'.join(map(str,ids))==row['outliers']
 for k,v in expected.items():
  err=abs(float(row[k])-v);worst=max(err,worst)
  assert err<2e-10,(row,k,v,err)
 if int(row['k'])>0:wins+=expected['senTruth']<expected['olsTruth']
 else:cleanwins+=expected['senTruth']<expected['olsTruth']
report=json.loads((p/'evidence/experiment.json').read_text())
assert report['robustWins']==wins and report['cleanWins']==cleanwins
# Independently select data with duplicates, reverse slopes, high offsets, and one gross outlier.
rng=np.random.default_rng(428)
cases=[[[0,2],[1,5],[2,8],[3,11]],[[0,0],[0,1],[1,2],[2,3]],[[1,-4],[2,-9],[3,-14],[4,100]],[[999900+i,3*(999900+i)-2999900] for i in range(8)]]
for i in range(48):
 x=rng.integers(-20,20,12);y=2.3*x+1.9+rng.normal(size=12)*.3
 y[i%12]+=20
 cases.append(np.column_stack([x,y]).tolist())
js="const M=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.fit(x))));"
results=json.loads(subprocess.check_output(['node','-e',js,str(p/'model.js')],input=json.dumps(cases),text=True))
for points,out in zip(cases,results):
 a,b=fit(points)
 for key,truth in [('ols',a),('sen',b)]:
  for k,v in [('slope',truth[0]),('intercept',truth[1])]:
   assert abs(out[key][k]-v)<1e-7*max(1.,abs(v)),(points,k,v,out[key][k])
  x,y=np.array(points).T
  assert abs(out[key]['rmse']-np.sqrt(np.mean((y-(truth[0]*x+truth[1]))**2)))<1e-7
print(f'Independent NumPy QR/Scipy joint Theil-Sen: 192 archive exact (<{worst:.3g} abs error), contaminated wins {wins}/144, clean wins {cleanwins}/48; 52 independent model cases passed')
