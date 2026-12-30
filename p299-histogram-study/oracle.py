import json,math,statistics
from pathlib import Path
rows=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text())
assert len(rows)==216
for r in rows:
 x=r['xs']; n=r['n']; t=r['type']; state=r['seed']
 for value in x:
  state=(1664525*state+1013904223)%2**32;u=state/2**32
  v=u if t=='uniform' else (math.sqrt(u/2) if u<.5 else 1-math.sqrt((1-u)/2)) if t=='triangle' else (u/2 if u<.5 else .75+(u-.5)/2)
  assert abs(v-value)<1e-15
 iqr=statistics.quantiles(x,n=4,method='inclusive')[2]-statistics.quantiles(x,n=4,method='inclusive')[0]
 assert abs(iqr-r['iqr'])<1e-14
 st=math.ceil(1+math.log2(n));fd=min(128,math.ceil(1/(2*iqr/n**(1/3)))) if iqr>0 else st
 def cdf(v):
  if t=='uniform':return v
  if t=='triangle':return 2*v*v if v<=.5 else 1-2*(1-v)**2
  return 2*v if v<=.25 else .5 if v<=.75 else 2*v-1
 for k,s in [(st,r['st']),(fd,r['fd'])]:
  assert s['k']==k
  counts=[sum((i/k<=v<(i+1)/k) or (v==1 and i==k-1) for v in x) for i in range(k)]
  assert counts==s['counts']
  h=[c*k/n for c in counts]
  true2={'uniform':1,'triangle':4/3,'mixture':2}[t]
  ise=sum(z*z/k-2*z*(cdf((i+1)/k)-cdf(i/k)) for i,z in enumerate(h))+true2
  assert abs(ise-s['ise'])<2e-12
print('PASS 216 cases: independent CDF integral, true density squared integral, independent counts, seeded samples and quantile')
