
import json, mpmath as mp
from pathlib import Path
mp.mp.dps=50
d=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text())
errs=[]
for row in d['data']:
 q=mp.mpf(str(row['q']))
 oracle=4*mp.ellipe(1-q*q)
 err=abs(mp.mpf(row['ref'])-oracle)/oracle
 assert err<mp.mpf('1e-11'),(q,err)
 errs.append(err)
print('PASS',len(errs),'independent 50-digit mpmath.ellipe comparisons; max relative difference',mp.nstr(max(errs),8))
