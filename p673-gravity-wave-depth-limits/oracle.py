import json,csv
from pathlib import Path
import mpmath as mp
mp.mp.dps=60
p=Path(__file__).resolve().parent/'evidence';data=json.loads((p/'experiment.json').read_text());out=[]
for a in data:
 x=mp.mpf(a['x']);fun=lambda k:mp.sqrt(k*mp.tanh(k));w=fun(x);cp=w/x;cg=mp.diff(fun,x);sh=1;dp=1/mp.sqrt(x);ref=[w,cp,cg,abs(sh-cp)/cp,abs(sh-cg)/cg,abs(dp-cp)/cp,abs(dp/2-cg)/cg]
 diff=max(abs(v-a[k]) for v,k in zip(ref,['w','cp','cg','shP','shG','dpP','dpG']));assert diff<mp.mpf('1e-13')
 out.append([a['x'],*[float(v) for v in ref],float(diff)])
with (p/'reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['kh','omega','cp','cg','shallow_phase_error','shallow_group_error','deep_phase_error','deep_group_error','oracle_diff']);w.writerows(out)
print('PASS',len(out),'60-digit derivative checks; max difference',max(r[-1] for r in out),'1% shallow/deep sample counts',sum(max(r[4:6])<=.01 for r in out),sum(max(r[6:8])<=.01 for r in out))
