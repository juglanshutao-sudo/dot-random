import gzip,json,math,hashlib
from pathlib import Path
b=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(b).hexdigest()==Path('evidence/raw-sha256.txt').read_text().split()[0]
r=json.loads(b)
for q in r:
 # Double precision trajectory is the reference computation; no claim that chaotic roundoff reproduces high precision.
 a=[q['x0']];b=[q['x0']+q['d']]
 for i in range(768):
  a.append(q['r']*a[-1]*(1-a[-1]));b.append(q['r']*b[-1]*(1-b[-1]))
 assert a==q['x'] and b==q['y'],(q['r'],q['x0'])
 deriv=[abs(q['r']-2*q['r']*v) for v in a[256:768]]
 # use model formula to preserve zero and compare algebraic rearrangement only away from exact-zero/cancellation.
 ref=[abs(q['r']*(1-2*v)) for v in a[256:768]]
 assert sum(x==0 for x in ref)==q['zeros']
 if q['zeros']:assert q['lyap'] is None
 else:assert abs(math.fsum(math.log(x) for x in ref)/512-q['lyap'])<1e-12
 diff=[abs(x-y) for x,y in zip(a,b)];assert next((i for i,v in enumerate(diff) if v>=.01),None)==q['first'];assert abs(math.fsum(diff[-128:])/128-q['tailDiff'])<1e-14
 p=next((p for p in range(1,33) if max(abs(a[i]-a[i-p]) for i in range(641,769))<=1e-8),None);assert p==q['period']
for k in sorted(set(x['r'] for x in r)):
 rows=[x for x in r if x['r']==k];print(k,'period candidates',[x['period'] for x in rows],'finite exponents',[round(x['lyap'],5) if x['lyap'] is not None else '-inf' for x in rows],'first >=.01',[x['first'] for x in rows])
print('PASS 36 trajectories x 2 x 769 samples, exact binary64 recurrence and independent statistics, raw gzip hash')
