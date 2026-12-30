import json,mpmath as mp
from pathlib import Path
mp.mp.dps=45
r=Path(__file__).resolve().parent
raw=json.loads((r/'evidence/experiment.json').read_text())
# Independent Taylor recurrence a_i[k+1] = c_i/(k+1) sum a_j[p] a_k[k-p].
def exact(I,w,steps,order):
 I=list(map(lambda x:mp.mpf(str(x)),I));w=list(map(lambda x:mp.mpf(str(x)),w));h=mp.mpf(10)/steps
 co=[(I[(i+1)%3]-I[(i+2)%3])/I[i] for i in range(3)]
 for _ in range(steps):
  a=[[x] for x in w]
  for k in range(order):
   for i in range(3):
    j,l=(i+1)%3,(i+2)%3
    a[i].append(co[i]*sum(a[j][p]*a[l][k-p] for p in range(k+1))/(k+1))
  w=[mp.polyval(list(reversed(x)),h) for x in a]
 return w
out=[]
for case in range(4):
 a=next(x for x in raw if x['case']==case);ref=exact(a['I'],a['initial'],100,20);ref2=exact(a['I'],a['initial'],200,22)
 out.append({'case':case,'reference':[str(y) for y in ref2],'convergence_inf':str(max(abs(x-y) for x,y in zip(ref,ref2))),'errors':[{'method':x['m'],'N':x['N'],'endpoint_inf':str(max(abs(mp.mpf(str(a))-b) for a,b in zip(x['last'],ref2)))} for x in raw if x['case']==case and x['status']=='complete']})
(r/'evidence/oracle.json').write_text(json.dumps(out,indent=2));print('Independent 45 digits Taylor, 4 cases, max refinement delta',max(mp.mpf(x['convergence_inf']) for x in out))
