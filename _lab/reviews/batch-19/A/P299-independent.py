import sys,json,math,subprocess,bisect
from pathlib import Path
import numpy as np
from collections import Counter
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())
def check(r):
 x=r['xs'];n=len(x);t=r['type'];iqr=np.quantile(x,.75)-np.quantile(x,.25)
 k=max(1,min(128,math.ceil(1+math.log2(n))));fd=max(1,min(128,math.ceil(n**(1/3)/(2*iqr)))) if iqr>0 else k
 assert abs(iqr-r['iqr'])<2e-16 and r['fallback']==(iqr==0)
 def cdf(z):
  if t=='uniform':return z
  if t=='triangle':return 2*z*z if z<=.5 else 1-2*(1-z)**2
  return 2*z if z<.25 else .5 if z<=.75 else .5+2*(z-.75)
 for name,bins in [('st',k),('fd',fd)]:
  a=r[name]; assert a['k']==bins
  count=Counter(min(bins-1,int(v*bins)) for v in x); c=[count[i] for i in range(bins)]
  d=[v*bins/n for v in c]
  assert a['counts']==c and a['dens']==d and abs(sum(d)/bins-1)<1e-14
  energy={'uniform':1,'triangle':4/3,'mixture':2}[t]
  ise=sum(v*v/bins-2*v*(cdf((j+1)/bins)-cdf(j/bins)) for j,v in enumerate(d))+energy
  assert abs(ise-a['ise'])<2e-12
def sample(r):
 s=r['seed'];out=[]
 for i in range(r['n']):
  s=(1664525*s+1013904223)%2**32;u=s/2**32;t=r['type'];out.append(u if t=='uniform' else (math.sqrt(u/2) if u<.5 else 1-math.sqrt((1-u)/2)) if t=='triangle' else (u/2 if u<.5 else .75+(u-.5)/2))
 assert out==r['xs']
for r in rows:sample(r);check(r)
assert len(rows)==216
extra=[dict(type=t,xs=x) for t in ['uniform','triangle','mixture'] for x in [[0]*8,[1]*8,[.5]*8,[0,1]*4,[0,.25,.5,.75,1,.1,.2,.3],[.5+i*1e-9 for i in range(8)]]]
extra=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(r=>({...r,...M.compare(r.xs,r.type)}))))",json.dumps(extra)],cwd=p))
for r in extra:check(r)
print(len(rows),'raw cases',sum(r['n'] for r in rows),'samples +',len(extra),'edge cases; CDF/energy, bins exact PASS; FD wins',sum(r['fd']['ise']<r['st']['ise']-1e-12 for r in rows),'St wins',sum(r['st']['ise']<r['fd']['ise']-1e-12 for r in rows))
