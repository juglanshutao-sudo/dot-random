import sys,json,gzip,csv,math,subprocess
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]).resolve()
table={'euler':([[]],[1.]),'heun':([[],[1.]],[.5,.5]),'rk4':([[],[.5],[0,.5],[0,0,1.]],[1/6,1/3,1/3,1/6])}
def advance(y,h,r,method):
 a,b=table[method];ks=[]
 for row in a:
  z=y+h*sum(x*k for x,k in zip(row,ks));ks.append(r*z*(1-z))
 return y+h*math.fsum(x*k for x,k in zip(b,ks))
def analytic(y,r,t):return y/(y+(1-y)*math.exp(-r*t)) if y else 0.
def verify(q):
 y,r,T,N,m=q['y0'],q['r'],q['T'],q['N'],q['method'];h=T/N;tr=q['trace'];assert q['h']==h and tr[0]==dict(t=0,y=y,truth=y,error=0)
 worst=0.;truthdiff=0.
 for i,a in enumerate(tr):
  truth=analytic(y,r,i*h);truthdiff=max(truthdiff,abs(truth-a['truth']));assert abs(truth-a['truth'])<1e-15 and a['t']==i*h
  assert abs(abs(a['y']-a['truth'])-a['error'])<1e-15*max(1,abs(a['y']))
  if i:
   v=advance(tr[i-1]['y'],h,r,m);d=abs(v-a['y'])/max(1,abs(a['y']));worst=max(worst,d);assert d<1e-11,(q['method'],i,v,a)
 assert q['max']==max(a['error'] for a in tr) and q['outside']==sum(a['y']<0 or a['y']>1 for a in tr)
 if len(tr)<N+1:
  z=advance(tr[-1]['y'],h,r,m);assert q['status']=='diverged' and (abs(z)>1e100 or not math.isfinite(z));steps=len(tr)
 else:
  assert q['status']==('outside' if q['outside'] else 'complete');assert q['endpointError']==tr[-1]['error'];steps=N
 assert q['evals']==steps*len(table[m][1]);assert (q['endpointError'] is None)==(q['status']=='diverged')
 return worst,truthdiff
archive=json.loads(gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()));assert len(archive)==189
rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==len(archive)
cases=[[y,r,T,N,m] for y in [0,1,.2] for r in [0,10] for T,N in [(.1,1),(30,1),(30,8192)] for m in table]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.run(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
mx=md=0.;points=0
for q in archive+out:
 a,b=verify(q);mx=max(mx,a);md=max(md,b);points+=len(q['trace'])
for row,q in zip(rows,archive):
 assert row['status']==q['status']
 for k in ['y0','r','N','h','max','outside','evals']:assert float(row[k])==float(q[k])
 assert (row['endpointError']=='' and q['endpointError'] is None) or float(row['endpointError'])==float(q['endpointError'])
print('189 archive +',len(cases),'boundaries,',points,'samples, independent Butcher local updates/analytic logistic; max normalized local discrepancy',mx,'truth delta',md)
