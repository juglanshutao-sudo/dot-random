import json,csv
from pathlib import Path
import mpmath as mp
mp.mp.dps=60
p=Path(__file__).resolve().parent/'evidence';rows=json.loads((p/'experiment.json').read_text());out=[]
for a in rows:
 R=mp.mpf(a['R']);t=(mp.mpf(a['m'])+(mp.mpf('.5') if a['type']=='bright' else 0))*a['lam']*mp.mpf('1e-6')/2
 lo=mp.mpf(0);hi=R
 for i in range(220):
  mid=(lo+hi)/2
  if R-mp.sqrt(R*R-mid*mid)<t:lo=mid
  else:hi=mid
 r=(lo+hi)/2;rp=mp.sqrt(2*R*t);rel=(rp-r)/r
 e=abs(mp.mpf(a['exact'])/r-1);ee=abs(mp.mpf(a['rel'])/rel-1)
 assert e<1e-14 and ee<1e-13
 out.append([a['R'],a['lam'],a['m'],a['type'],float(r),float(rel),float(e),float(ee)])
with (p/'reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['R','lambda','m','type','root_mm','rel','radius_relative_error','relative_error_check']);w.writerows(out)
print('PASS',len(out),'independent bisections, radius max rel error',max(x[6] for x in out),'relative-error check',max(x[7] for x in out),'geometric percent range',min(x[5]*100 for x in out),max(x[5]*100 for x in out))
