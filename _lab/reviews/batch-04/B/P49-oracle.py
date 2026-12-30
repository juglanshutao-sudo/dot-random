"""P49 verify synthetic calibration data using SciPy and NumPy independent implementations."""
import json, subprocess, csv, math
from pathlib import Path
import numpy as np
from scipy.stats import theilslopes

def fit(points):
 p=np.asarray(points,dtype=float);x,y=p.T;c=np.linalg.lstsq(np.c_[x,np.ones(len(x))],y,rcond=None)[0];rob=theilslopes(y,x,method='joint');return c,np.array([rob.slope,rob.intercept])
def truth_rmse(coef):
 x=np.arange(41)/2;return np.sqrt(np.mean((coef[0]*x+coef[1]-(2+1.5*x))**2))

def source(seed,k,amp,loc):
 state=seed
 def rand():
  nonlocal state
  state=(1664525*state+1013904223)%2**32
  return state/2**32
 pts=[[x,2+1.5*x+.6*(rand()-.5)] for x in range(21)]
 if loc=='end':ids=list(range(20,20-k,-1))
 else:
  ids=list(range(21))
  for i in range(20,0,-1):
   j=math.floor(rand()*(i+1));ids[i],ids[j]=ids[j],ids[i]
  ids=ids[:k]
 for i in ids:pts[i][1]+=amp
 return pts,sorted(ids)

rows=list(csv.DictReader(Path('evidence/grid.csv').open()));assert len(rows)==192
wins=cleanwin=0;maxerr=0
for r in rows:
 seed,k,amp,loc=int(r['seed']),int(r['k']),float(r['amp']),r['loc'];d,ids=source(seed,k,amp,loc);ols,sen=fit(d)
 assert ';'.join(map(str,ids))==r['outliers'];errs=[abs(float(r['olsTruth'])-truth_rmse(ols)),abs(float(r['senTruth'])-truth_rmse(sen)),abs(float(r['olsSlope'])-ols[0]),abs(float(r['senSlope'])-sen[0])];maxerr=max(maxerr,*errs);assert max(errs)<1e-8,(r,errs)
 wins+=k>0 and truth_rmse(sen)<truth_rmse(ols);cleanwin+=k==0 and truth_rmse(sen)<truth_rmse(ols)
summary=json.loads(Path('evidence/experiment.json').read_text());assert summary['robustWins']==wins and summary['cleanWins']==cleanwin
cases=[[(0,2),(1,4),(2,6)],[(0,1),(0,3),(1,2),(2,5),(2,6)],[(0,0),(1,0),(2,0),(3,100)],[(0,0),(1,-2),(2,-4),(3,-6),(4,-8)]]
rs=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(M.fit)))"],input=json.dumps(cases).encode()))
for d,r in zip(cases,rs):
 o,s=fit(d);assert np.allclose(o,[r['ols']['slope'],r['ols']['intercept']],atol=1e-8);assert np.allclose(s,[r['sen']['slope'],r['sen']['intercept']],atol=1e-8)
print('SciPy Theil-Sen joint + NumPy least squares independent reconstruction:',len(rows),'all rows, max error',maxerr,'robust contaminated wins',wins,'clean wins',cleanwin,'plus duplicate x and exact/outlier/signed cases')
