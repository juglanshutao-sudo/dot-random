from pathlib import Path
import json,sys,math,mpmath as mp
mp.mp.dps=60
p=Path(sys.argv[1])
rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==54
fs={'square':(lambda x:x*x,mp.mpf(1)/3),'quartic':(lambda x:x**4,mp.mpf(1)/5),'exp':(mp.exp,mp.e-1),'sin':(lambda x:mp.sin(mp.pi*x),2/mp.pi),'cusp':(lambda x:x**(mp.mpf(3)/2),mp.mpf(2)/5),'kink':(lambda x:abs(x-mp.mpf(1)/3),mp.mpf(5)/18)}
maxdiff=0
for row in rows:
 f,exact=fs[row['k']];n=row['n'];h=mp.mpf(1)/n;v=[f(i*h) for i in range(n+1)];assert row['calls']==len(v)==len(row['y'])
 assert max(abs(float(a)-b) for a,b in zip(v,row['y']))<2e-15
 trap=h*mp.fsum((a+b)/2 for a,b in zip(v,v[1:]))
 # Exact quadratic interpolant integral over adjacent pairs. 
 simp=h*mp.fsum((v[i]+4*v[i+1]+v[i+2])/3 for i in range(0,n,2))
 for key,expected in [('exact',exact),('trap',trap),('simpson',simp),('et',abs(trap-exact)),('es',abs(simp-exact))]:
  er=abs(float(expected)-row[key]);maxdiff=max(maxdiff,er);assert er<4e-14,(row['k'],n,key,er)
print('54 rows: 60-digit independent arithmetic/analytic integrals, shared n+1 samples, max absolute metric difference',maxdiff)
for k in fs:
 a,b=[next(x for x in rows if x['k']==k and x['n']==n) for n in (64,128)]
 print(k, 'trapezoid order', math.log2(a['et']/b['et']) if a['et'] and b['et'] else 'roundoff/zero', 'Simpson order',math.log2(a['es']/b['es']) if a['es'] and b['es'] else 'roundoff/zero')
