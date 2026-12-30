import json,csv
from pathlib import Path
import mpmath as mp
mp.mp.dps=55
p=Path(__file__).resolve().parent/'evidence';data=json.loads((p/'experiment.json').read_text());out=[]
for a in data:
 mode,coef,exp,N=[a[k] for k in ['mode','a','p','N']]
 fun=(lambda x:(1+coef*x)/mp.sqrt(x)) if mode=='sqrt' else (lambda x:(1+coef*x)*mp.log(x))
 exact=mp.quad(fun,[0,.5,1]);d=mp.mpf(0);v=mp.mpf(0)
 for i in range(N):
  t=(mp.mpf(i)+mp.mpf('.5'))/N
  d+=fun(t);v+=fun(t**exp)*exp*t**(exp-1)
 d/=N;v/=N
 delta=max(abs(d-a['dir']),abs(v-a['tr']),abs(exact-a['exact']))
 assert delta<1e-13,(a,delta)
 out.append([mode,coef,exp,N,float(abs(d-exact)),float(abs(v-exact)),float(delta)])
with (p/'reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['mode','a','p','N','direct_error','transformed_error','oracle_delta']);w.writerows(out)
print('PASS',len(out),'high precision midpoint comparisons; max numeric delta',max(x[-1] for x in out),'transformed improvement',sum(x[5]<x[4] for x in out))
