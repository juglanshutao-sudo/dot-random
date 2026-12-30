import json,gzip,hashlib,base64,numpy as np
B=[[255,255,255],[42,85,155],[223,170,72]]
def pred(s,b,a,m):
 S=np.array(s)/255;D=np.array(B[b])/255
 C=S if m=='normal'else S*D if m=='multiply'else 1-(1-S)*(1-D)
 return np.floor(255*(a*C+(1-a)*D)+.5+1e-10)
if __name__=='__main__':
 r=json.load(open('evidence/pixels.json'))['cases'];raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw.sha256').read().strip();images=[base64.b64decode(v)for v in json.loads(raw)];errs=[]
 for q in r:
  x=q['input'];v=pred(x['s'],x['b'],x['a'],q['mode']);assert np.array_equal(v,x['pred'][q['mode']])
  rawimg=images[q['rawIndex']];assert hashlib.sha256(rawimg).hexdigest()==q['sha'];W,H=q['size'];X,Y=q['pixel'];p=np.frombuffer(rawimg,np.uint8).reshape(H,W,3)[Y,X];assert np.array_equal(p,q['actual']);err=max(abs(p.astype(float)-v));assert err<=3;errs.append(err)
 print('PASS',len(r),'raw RGB pixels independently decompressed/hashed and normalized sRGB blend/source-over; max channel error',max(errs))
