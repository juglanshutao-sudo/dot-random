import json,gzip,hashlib
from fractions import Fraction as F
def check(a,row):
 length,cal,dash=[a[k]for k in ['length','cal','dash']];assert len(row)==200 and a['native']==length
 d=F(length*dash,cal);assert abs(float(d)-a['pred'])<1e-12
 n=0
 for x,red in enumerate(row):
  u=F(2*x+1,2)-10
  # check away from clipping and boundaries; nearest distance via remainder, exact rational.
  t=u%d;distance=min(t,d-t)
  if min(abs(u),abs(u-length),distance)<F(4,5):continue
  expected=0<=u<length and (u//d)%2==0
  assert (red<128)==expected,(a,x,red,expected);n+=1
 return n
if __name__=='__main__':
 raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw.sha256').read().strip();rs=json.loads(raw)['cases'];assert len(rs)==72;n=sum(check(r['actual'],r['row'])for r in rs)
 print('PASS 72 archive native SVG dash raster scanlines, exact hash, independent Fraction length calibration and',n,'interior pixel centers away from antialiasing boundaries')
