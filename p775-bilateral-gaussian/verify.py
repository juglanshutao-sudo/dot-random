import json,gzip,hashlib,numpy as np
raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw-sha256.txt').read().split()[0]
data=json.loads(raw);mx=0
for e in data:
 im=np.array(e['image'],dtype=float).reshape(33,33);truth=np.array(e['clean'],dtype=float).reshape(33,33);s=e['sigma'];rs=e['range'];r=int(np.ceil(3*s));g=np.empty_like(im);b=g.copy()
 for y in range(33):
  for x in range(33):
   yy=np.arange(max(0,y-r),min(33,y+r+1));xx=np.arange(max(0,x-r),min(33,x+r+1));K=np.exp(-((yy[:,None]-y)**2+(xx[None,:]-x)**2)/(2*s*s));win=im[np.ix_(yy,xx)];W=K*np.exp(-(win-im[y,x])**2/(2*rs*rs));g[y,x]=(win*K).sum()/K.sum();b[y,x]=(win*W).sum()/W.sum()
 for v,key in [(g,'gaussian'),(b,'bilateral')]:
  err=np.max(np.abs(v-np.array(e[key]).reshape(33,33)));mx=max(mx,err);assert err<1e-12
  m=e[key+'Metrics'];assert abs(np.sqrt(np.mean((v-truth)**2))-m['rmse'])<1e-12
  flat=np.ones((33,33),bool)
  for y in range(33):
   for x in range(33):flat[y,x]=np.all(truth[max(y-1,0):y+2,max(x-1,0):x+2]==truth[y,x])
  edgeX=np.diff(truth,axis=1)!=0;edgeY=np.diff(truth,axis=0)!=0
  edge=np.concatenate([np.abs(np.diff(v,axis=1))[edgeX],np.abs(np.diff(v,axis=0))[edgeY]])
  assert abs(edge.mean()-m['edgeContrast'])<1e-12 and abs(np.sqrt(np.mean((v[flat]-truth[flat])**2))-m['flatRmse'])<1e-12
print(len(data),'independent direct clipped-window filters and metric checks; max numerical error',mx)
