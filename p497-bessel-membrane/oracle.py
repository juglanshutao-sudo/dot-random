
from pathlib import Path
import json,mpmath as mp
mp.mp.dps=50
rows=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text())['data'];maximum=mp.mpf(0)
for row in rows:
 m,n=row['m'],row['n']
 oracle=mp.besseljzero(m,n);err=abs(mp.mpf(row['root'])/oracle-1);maximum=max(maximum,err);assert err<mp.mpf('1e-12'),(m,n,err)
 assert row['bracket'][0]<oracle<row['bracket'][1]
 for key,ref in [('errBeta',abs(mp.mpf(row['beta'])/oracle-1)),('errCorr',abs(mp.mpf(row['corr'])/oracle-1))]:
  assert abs(mp.mpf(row[key])-ref)<mp.mpf('1e-12')
print('PASS',len(rows),'independent 50-digit mpmath.besseljzero checks; maximum relative root error',mp.nstr(maximum,10))
