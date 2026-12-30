from pathlib import Path
from fractions import Fraction as F
import json
rows=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text());assert len(rows)==180
def frac(d):return F(int(d['n']),int(d['d']))
for r in rows:
 a=list(map(float,r['xs']));truth=sum(map(F,a),F());dec=sum(map(F,r['xs']),F())
 assert truth==frac(r['binary']) and dec==frac(r['decimal'])
 naive=0.;kahan=0.;c=0.
 for x in a:
  naive+=x;y=x-c;t=kahan+y;c=(t-kahan)-y;kahan=t
 def pair(a):
  if len(a)==1:return a[0]
  i=len(a)//2;return pair(a[:i])+pair(a[i:])
 err={}
 for k,v,ops in [('naive',naive,len(a)),('kahan',kahan,4*len(a)),('pairwise',pair(a),len(a)-1)]:
  z=r[k];assert float(z['value'])==v and z['ops']==ops
  e=F(v)-truth;assert e==frac(z['error']);err[k]=abs(e)
 assert r['best']==[k for k,v in err.items() if v==min(err.values())]
print('PASS all 180 Python Fraction exact binary64/decimal sums, independent algorithm replay, signed errors, operation counts')
