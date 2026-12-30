import json,math
from fractions import Fraction
rows=json.load(open('evidence/experiment.json'));assert len(rows)==180
f=lambda x:Fraction(int(x['n']),int(x['d']))
for r in rows:
 a=[float(s) for s in r['xs']];dec=sum(Fraction(s) for s in r['xs']);binary=sum(Fraction.from_float(x) for x in a)
 assert f(r['decimal'])==dec and f(r['binary'])==binary
 naive=0.;kahan=0.;c=0.
 for x in a:
  naive+=x;y=x-c;t=kahan+y;c=(t-kahan)-y;kahan=t
 def pair(a):
  if len(a)==1:return a[0]
  mid=len(a)//2;return pair(a[:mid])+pair(a[mid:])
 expected={'naive':(naive,len(a)),'kahan':(kahan,4*len(a)),'pairwise':(pair(a),len(a)-1)}
 errs={}
 for k,(v,ops) in expected.items():
  error=Fraction.from_float(v)-binary;errs[k]=abs(error)
  assert float(r[k]['value'])==v and r[k]['ops']==ops and f(r[k]['error'])==error
 assert r['best']==[k for k in expected if errs[k]==min(errs.values())]
print('PASS all180 experiment rows, exact decimal/binary Fraction totals, binary64 algorithm results and exact rational errors')
