import json,csv
from pathlib import Path
import mpmath as mp
mp.mp.dps=60
p=Path(__file__).resolve().parent/'evidence';data=json.loads((p/'experiment.json').read_text());out=[]
for a in data:
 t=mp.mpf(a['a'])*mp.pi/180;k=mp.sin(t/2);r=2*mp.ellipk(k*k)/mp.pi
 err=abs(a['exact']-r)
 if a['N']==1024:assert err<mp.mpf('3e-5')
 out.append([a['a'],a['N'],float(r),float(err),*[float((r-a[s])/r) for s in ['s0','s2','s4','s6']]])
with (p/'reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['amplitude_deg','N','reference','abs_quadrature_error','small_angle_relative','order2_relative','order4_relative','order6_relative']);w.writerows(out)
print('PASS',len(out),'independent elliptic values; max error by N',[(n,max(r[3] for r in out if r[1]==n)) for n in [16,64,256,1024]],'max small-angle error',max(r[4] for r in out))
