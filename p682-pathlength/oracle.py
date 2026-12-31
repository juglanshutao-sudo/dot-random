import json,gzip,hashlib,pathlib
from fractions import Fraction as F
r=pathlib.Path(__file__).parent/'evidence';raw=gzip.decompress((r/'raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(r/'raw.sha256').read_text().strip();j=json.loads(raw);checked=0
for c in j['cases']:
 a=c['actual'];d=F(a['length']*a['dash'],a['cal']);assert abs(float(d)-a['pred'])<1e-9 and a['native']==a['length']
 for x,z in enumerate(c['row']):
  u=F(2*x+1,2)-10
  if min(abs(u),abs(u-a['length']),abs(u-round(u/d)*d))<F(4,5):continue
  expected=0<=u<a['length'] and (u//d)%2==0;assert (z<128)==expected,(a,x,z);checked+=1
print(j['browser'],len(j['cases']),'cases',checked,'interior threshold pixels independent Fraction model PASS')
