import gzip,json,hashlib,numpy as np
from pathlib import Path
from reference import decode_srgb,encode_srgb,srgb_to_oklab,oklab_to_srgb
def predict(a,b,w,s):
 a,b=np.array(a)/255,np.array(b)/255
 if s=='srgb':return w*a+(1-w)*b
 if s=='srgb-linear':return np.array([encode_srgb(w*decode_srgb(x)+(1-w)*decode_srgb(y)) for x,y in zip(a,b)])
 return oklab_to_srgb(w*srgb_to_oklab(a)+(1-w)*srgb_to_oklab(b))
def verify(a,b,w,s,actual):
 enc=predict(a,b,w,s);lin=np.array([decode_srgb(x) for x in enc]);inside=bool(np.min(lin)>=-1e-6 and np.max(lin)<=1+1e-6)
 if inside:
  rgb=np.floor(np.clip(enc,0,1)*255+.5)
  assert max(abs(actual-rgb))<=2,(a,b,w,s,actual,rgb)
 return inside
if __name__=='__main__':
 raw=gzip.decompress(Path('evidence/pixels.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/pixels.sha256').read_text().strip()
 rows=json.loads(raw)['cases'];counts=[0,0]
 for k in rows:
  a,b,w=k['v']['a'],k['v']['b'],k['v']['w']/100
  for r,px in zip(k['rows'],k['actual']):
   inside=verify(a,b,w,r['space'],np.array(px));assert inside==r['inGamut']
   counts[not inside]+=1
 print('PASS',len(rows),'archived conditions; in-gamut / excluded outside',counts)
