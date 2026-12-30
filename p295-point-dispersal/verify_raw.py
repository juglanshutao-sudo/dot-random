"""Independent squared-distance oracle for exported experiment rows."""
import json,math,itertools
from pathlib import Path
p=Path(__file__).parent
rows=json.loads((p/'evidence/raw.json').read_text())
for r in rows:
 for key in ['uniform','disk']:
  m=r[key]; pts=m['points']; n=len(pts)
  minima=[float('inf')]*n
  for (i,a),(j,b) in itertools.combinations(enumerate(pts),2):
   d=(a[0]-b[0])**2+(a[1]-b[1])**2
   minima[i]=min(minima[i],d);minima[j]=min(minima[j],d)
  probes=[math.sqrt(min((x/20-a[0])**2+(y/20-a[1])**2 for a in pts)) for x in range(21) for y in range(21)]
  for name,v in [('min',math.sqrt(min(minima))),('meanNN',math.fsum(map(math.sqrt,minima))/n),('gridMax',max(probes)),('gridMean',math.fsum(probes)/441)]:
   assert abs(m[name]-v)<1e-13,(r['n'],key,name,m[name],v)
  assert m['attempts']==m['rejected']+n and m['success']==(n==r['n'])
  if key=='disk':assert min(minima)>=r['r']**2-1e-14
print('PASS independent squared-distance oracle',len(rows)*2,'point sets and',len(rows)*2*441,'grid probes')
