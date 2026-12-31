import json,gzip,hashlib,base64,numpy as np
P=[[[20,40,200],[220,170,30]],[[235,20,110],[30,170,140]]]
def pred(r,b,px):
 x=px[0]+.5;t=(x-b['x'])/b['w'] if r['mode']=='objectBoundingBox'else (x-20)/180
 A,B=np.array(P[r['p']]);return np.floor(A+(B-A)*np.clip(t,0,1)+.5)
if __name__=='__main__':
 raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw.sha256').read().strip();I=[base64.b64decode(x)for x in json.loads(raw)];r=json.load(open('evidence/pixels.json'))['cases'];err=[]
 for q in r:
  z=q['r'];assert z['unit']==(2 if z['mode']=='objectBoundingBox'else 1)
  pix=I[q['rawIndex']];assert hashlib.sha256(pix).hexdigest()==q['sha'];W,H=q['size'];x,y=q['pixel'];actual=np.frombuffer(pix,np.uint8).reshape(H,W,3)[y,x];assert np.array_equal(actual,q['actual'])
  e=max(abs(actual-pred(z,q['box'],q['pixel'])));assert e<=3;err.append(e)
 print('PASS',len(r),'archived RGB pixels hash-verified and independent gradient coordinate mapping/color interpolation; max error',max(err))
