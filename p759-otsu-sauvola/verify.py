import json,gzip,hashlib,numpy as np
raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw-sha256.txt').read().split()[0]
data=json.loads(raw);mx=0
for d in data:
 im=np.array(d['image'],dtype=float).reshape(48,48);truth=np.array(d['truth'],bool).reshape(48,48)
 hist=np.bincount(im.astype(int).ravel(),minlength=256);total=int((hist*np.arange(256)).sum());n=im.size
 # compare exact integer rational criterion to avoid tie ambiguity
 from fractions import Fraction
 score=[]
 for t in range(255):
  left=int(hist[:t+1].sum());right=n-left
  if left and right:
   ls=int((hist[:t+1]*np.arange(t+1)).sum());score.append((Fraction((ls*n-total*left)**2,left*right),-t))
 threshold=-max(score)[1];assert threshold==d['threshold']
 ref=np.zeros_like(im);r=(d['w']-1)//2
 for y in range(48):
  for x in range(48):
   win=im[max(0,y-r):min(48,y+r+1),max(0,x-r):min(48,x+r+1)]
   ref[y,x]=win.mean()*(1+.2*(win.std(ddof=0)/128-1))
 err=np.max(np.abs(ref-np.array(d['thresholdMap']).reshape(48,48)));mx=max(mx,err);assert err<1e-10
 for key,mask in [('global',im<=threshold),('local',im<=ref)]:
  assert np.array_equal(mask,np.array(d[key],bool).reshape(48,48));m=d[key+'Metrics'];tp=np.sum(mask&truth);fp=np.sum(mask&~truth);fn=np.sum(~mask&truth);tn=np.sum(~mask&~truth);assert [tp,fp,fn,tn]==[m[k] for k in ['tp','fp','fn','tn']]
print(len(data),'exact rational Otsu, direct clipped-window Sauvola and all confusion counts; max threshold error',mx)
