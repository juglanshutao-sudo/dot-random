"""Independent Python reconstruction of all published 75 mixture cases."""
from pathlib import Path
from statistics import stdev
import csv,math,json
root=Path(__file__).resolve().parents[4]
rows=list(csv.DictReader((root/'p18-tolerance-stack/evidence/grid.csv').open()))
assert len(rows)==75
orient={'aligned':[1,1,1,1],'opposed':[1,1,-1,-1],'mixed':[1,1,1,-1]}
maxsd=0;fail=0
for row in rows:
    rho=float(row['rho']);seed=int(row['seed']);n=int(row['n'])
    s=seed
    def rand():
        global s
        s=(1664525*s+1013904223)%2**32
        return s/2**32
    direction=orient[row['scenario']]
    sd=math.sqrt(sum((1 if i==j else rho*direction[i]*direction[j])*.12*.12/3 for i in range(4) for j in range(4)))
    actual=[];accept=0
    for k in range(n):
        shared=rand()<rho;u=2*rand()-1
        v=.12*sum(direction)*u if shared else sum(.12*(2*rand()-1) for _ in range(4))
        actual.append(v)
        accept+=(-.2 <= v <= .2)
    sdev=stdev(actual)
    assert all(-.48<=x<=.48 for x in actual)
    assert abs(float(row['covarianceSD'])-sd)<1e-14
    assert abs(float(row['mcSD'])-sdev)<1e-12
    assert abs(float(row['passRate'])-accept/n)<1e-12
    assert row['insideWorst']=='true'
    rel=abs(sdev-sd)/sd if sd else abs(sdev)
    maxsd=max(maxsd,rel);fail+=rel>=.05
print(json.dumps({'cases':len(rows),'real_reproduced_samples':sum(int(row['n']) for row in rows),'worst_relative_error':maxsd,'over_5_percent':fail,'method':'independent Python stdev + covariance double sum; same LCG protocol'},ensure_ascii=False))
assert fail==0
