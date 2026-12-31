from common import *
import gzip,base64,numpy as np
from fractions import Fraction as F
P=[[[245,45,45],[40,90,230],[255,255,255]],[[40,195,205],[240,145,30],[30,40,65]],[[255,255,255],[0,0,0],[190,140,215]]]
zones=['background','A','overlap','B']
def ref(a,p,mode,z):
 A,B,C=P[p];a=F(str(a))
 # Exact expanded weights for group or child, no intermediate quantization.
 weights=[0,0,1] if z=='background' else [a,0,1-a] if z=='A' else [0,a,1-a] if z=='B' or mode=='group' else [a*(1-a),a,(1-a)**2]
 result=[]
 for i in range(3):
  x=sum(F(v)*w for v,w in zip([A[i],B[i],C[i]],weights));result.append((2*x.numerator+x.denominator)//(2*x.denominator))
 return result
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='f5e7ae9591af592f73770a64207934a1c694da0b99cd2e527c8346650b7b1fb5';blob=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();raw=json.loads(blob);cases=json.loads((p/'evidence/pixels.json').read_text())['cases'];assert len(cases)==192;errs=[]
 for r in cases:
  a=r['input'];mode=r['mode'];v=ref(a['a'],a['p'],mode,a['z']);assert v==a[mode]
  rgb=base64.b64decode(raw[r['rawIndex']]);assert hashlib.sha256(rgb).hexdigest()==r['sha'];w,h=r['size'];x,y=r['pixel'];q=np.frombuffer(rgb,dtype=np.uint8).reshape(h,w,3)[y,x].astype(int)
  assert q.tolist()==r['actual'];err=max(abs(q-v));assert err<=3;errs.append(err)
 print('PASS 192 archived actual RGB pixel hashes, exact expanded Fraction source-over weights, max channel diff',max(errs))
