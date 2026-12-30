from decimal import Decimal as D,getcontext
from pathlib import Path
import json,gzip
getcontext().prec=55
r=Path(__file__).resolve().parent
raw=json.loads(gzip.decompress((r/'evidence/experiment.json.gz').read_bytes()));mx=D(0);n=0;event_diff=D(0)
for z in raw:
 h0=D(str(z['h0']));k=D(str(z['ratio']))*(D('19.62').sqrt());T=2*h0.sqrt()/k
 event_diff=max(event_diff,abs(T-D(str(z['T']))))
 for row in z['rows']:
  exact=h0*max(D(0),1-D(str(row['t']))/T)**2
  mx=max(mx,abs(exact-D(str(row['exact']))));n+=1
print('55-digit Decimal analytic reference; rows',n,'max analytic time error',event_diff,'max height error',mx)
assert mx<D('1e-12') and event_diff<D('1e-9')
