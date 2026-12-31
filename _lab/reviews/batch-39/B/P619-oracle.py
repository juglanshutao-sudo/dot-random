import gzip,json,hashlib,base64,numpy as np
from pathlib import Path
# Independent areas from original SVG rect path proportions.
AREA={'solid':80*60,'bars':2*16*44,'ring':64*48-32*24}
def measure(im):
 a=np.array(im,dtype=np.int16)[:,90:,:];assert np.max(np.ptp(a,axis=2))<=1
 D=255-a[:,:,0];Y,X=np.where(D>=5)
 return len(X),[int(X.min()+90),int(Y.min()),int(X.max()+91),int(Y.max()+1)],int(D.sum())
def check(im,s,mode,blur):
 count,box,dark=measure(im);exp=4800 if mode=='box'else AREA[s]
 if blur==0:assert count==exp and dark==255*exp
 else:assert count>exp and .88*exp*255<dark<1.1*exp*255
 return count,box,dark
if __name__=='__main__':
 raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw.sha256').read().strip();I=[base64.b64decode(v)for v in json.loads(raw)];r=json.load(open('evidence/pixels.json'))['cases']
 for q in r:
  b=I[q['rawIndex']];assert hashlib.sha256(b).hexdigest()==q['sha'];W,H=q['size'];a=np.frombuffer(b,dtype=np.uint8).reshape(H,W,3)
  c,box,dark=check(a,q['s'],q['mode'],q['blur']);assert (c,box,dark)==(q['count'],q['bbox'],q['dark'])
 print('PASS',len(r),'raw RGB captures independently hash/raster area/threshold bbox/integrated dark energy, geometric no-blur exact and blur bounds')
