import json,gzip,base64,hashlib,numpy as np
r=json.load(open('evidence/geometry.json'))['cases']
raw=gzip.open('evidence/raster.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raster.sha256').read().strip()
pix=json.loads(raw);assert len(pix)==len(r)
for q, pair in zip(r,pix):
 rawpair=[base64.b64decode(v)for v in pair];assert [hashlib.sha256(v).hexdigest()for v in rawpair]==q['hashes']
 w,h=q['pixelSize'];A,B=[np.frombuffer(v,np.uint8).reshape(h,w,3)for v in rawpair];mask=np.any(A!=B,axis=2)
 assert int(mask.sum())==q['pixelDiffCount']
 if mask.any():
  yy,xx=np.where(mask);assert [int(xx.min()),int(yy.min()),int(xx.max()+1),int(yy.max()+1)]==q['diffBox']
 else:assert q['diffBox'] is None
 a,b=q['native'];assert a['client']==b['client']==q['requestedWidth'] and a['scroll']==b['scroll'] and abs(a['range']-b['range'])<.01
 assert a['direction']==b['direction']==q['dir'] and a['css']=='clip' and b['css']=='ellipsis'
 over=a['scroll']>a['client'];assert bool(q['pixelDiffCount'])==over
 assert (q['hashes'][0]!=q['hashes'][1])==over
 if over:
  x,y,X,Y=q['diffBox'];w,h=q['pixelSize'];assert 0<=x<X<=w and 0<=y<Y<=h
print('PASS',len(r),'archived native geometry and raster difference/hash witnesses')
