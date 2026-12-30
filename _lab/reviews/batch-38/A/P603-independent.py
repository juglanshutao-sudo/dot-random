from common import *
import gzip,base64, numpy as np
from fractions import Fraction as F
S=[[255,0,0],[0,255,0],[0,0,255],[0,0,0],[255,255,255],[128,128,128],[38,154,214],[240,92,121]]
B=[[255,255,255],[42,85,155],[223,170,72]]
MODES=['normal','multiply','screen']
def ref(s,b,a,mode):
 alpha=F(str(a));out=[]
 for f,d in zip(s,b):
  u,v=F(f,255),F(d,255)
  blended=u if mode=='normal' else u*v if mode=='multiply' else u+v-u*v
  z=255*(alpha*blended+(1-alpha)*v);out.append((2*z.numerator+z.denominator)//(2*z.denominator))
 return out
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='8465c928b6abf21c98022e693765c0f1b0f43f25a9dd7326237c4bc59e1287ed'
 blob=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();raw=json.loads(blob)
 data=json.loads((p/'evidence/pixels.json').read_text());cases=data['cases'];assert len(cases)==432;errs=[]
 for r in cases:
  a=r['input'];mode=r['mode'];pred=ref(a['s'],B[a['b']],a['a'],mode);assert pred==a['pred'][mode]
  im=base64.b64decode(raw[r['rawIndex']]);assert hashlib.sha256(im).hexdigest()==r['sha'];w,h=r['size'];x,y=r['pixel'];actual=np.frombuffer(im,dtype=np.uint8).reshape(h,w,3)[y,x].astype(int)
  assert actual.tolist()==r['actual'];err=int(np.max(abs(actual-pred)));assert err<=3;errs.append(err)
 print('PASS 432 archive screenshot pixels exact Fraction blend reference and hash, max channel error',max(errs))
