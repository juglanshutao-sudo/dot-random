import mpmath as mp,json,csv
from pathlib import Path
mp.mp.dps=60
p=Path(__file__).resolve().parent/'evidence'
data=json.loads((p/'experiment.json').read_text());out=[];diff=0
for r in data:
 n=r['n']
 for a in r['data']:
  q=mp.mpf(str(a['q']));ref=2*mp.besselj(1,q)/q if q else mp.mpf(1)
  mid=2/n*sum((mp.mpf(i)+mp.mpf('.5'))/n*mp.besselj(0,q*(mp.mpf(i)+mp.mpf('.5'))/n) for i in range(n))
  err=max(abs(ref-a['a']),abs(mid-a['b']));assert err<mp.mpf('1e-9')
  diff=max(diff,float(err));out.append([n,a['q'],float(ref),float(mid),float(err)])
 z=mp.findroot(lambda q:sum((mp.mpf(i)+mp.mpf('.5'))/n*mp.besselj(0,q*(mp.mpf(i)+mp.mpf('.5'))/n) for i in range(n)),(3,5))
 assert abs(z-r['root'])<mp.mpf('1e-10')
 print(n,'max A error',r['maxA'],'max I error',r['maxI'],'first zero',r['root'])
with (p/'reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['N','q','exact','midpoint','oracle_diff']);w.writerows(out)
print('PASS',len(out),'independent 60-digit values, five roots; max diff',diff)
