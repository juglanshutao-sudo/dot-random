from common import *
from fractions import Fraction as F
import gzip,base64,numpy as np
S=[[245,50,35],[35,175,224],[255,255,255],[0,0,0]]
P=[[[50,105,170],[210,170,58]],[[230,195,180],[48,125,90]]]
def ref(s,b,a,m,iso,inside):
 # Compositing isolated group with no internal backdrop: normal source-over; otherwise usual blend formula.
 if iso and not inside:m='normal'
 A=F(str(a));out=[]
 for x,y in zip(s,b):
  u,v=F(x,255),F(y,255)
  q=u if m=='normal' else u*v if m=='multiply' else 1-(1-u)*(1-v)
  t=255*(A*q+(1-A)*v);out.append((2*t.numerator+t.denominator)//(2*t.denominator))
 return out
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='719dd788940f6f03a4f210c236cfb9fe7e799412f382c9d651b1d91fb88d1821';blob=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();raw=json.loads(blob)
 cases=json.loads((p/'evidence/pixels.json').read_text())['cases'];assert len(cases)==576;err=0
 for r in cases:
  a=r['input'];iso=r['iso'];expect=ref(a['s'],P[a['p']][int(a['inside'])],a['a'],a['m'],iso,a['inside']);assert expect==a['isolate' if iso else 'auto']
  rgb=base64.b64decode(raw[r['rawIndex']]);assert hashlib.sha256(rgb).hexdigest()==r['sha'];w,h=r['size'];x,y=r['pixel'];v=np.frombuffer(rgb,dtype=np.uint8).reshape(h,w,3)[y,x].astype(int)
  assert v.tolist()==r['actual'];d=max(abs(v-expect));err=max(err,d);assert d<=3
 print('PASS 576 archived real pixels/hash, independent exact Fraction source-over and blend/isolation reference, max channel diff',err)
