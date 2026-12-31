import gzip,json,hashlib,math,numpy as np
from pathlib import Path
from scipy.ndimage import correlate
raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw-sha256.txt').read_text().strip()
a=json.loads(raw);maxerr=0;win={0:[0,0,0],2:[0,0,0],8:[0,0,0]}
for r in a:
 n=r['n'];t=np.deg2rad(r['deg']);x,y=np.meshgrid(np.arange(n)-(n-1)/2,np.arange(n)-(n-1)/2);d=x*np.cos(t)+y*np.sin(t)-.23;assert np.max(abs(d.ravel()-r['dist']))<1e-12
 mask=abs(d)<=1.5;mask[[0,-1],:]=False;mask[:,[0,-1]]=False;I=np.array(r['a']).reshape(n,n)
 for key,w in [('sobel',[1,2,1]),('scharr',[3,10,3])]:
  k=np.outer(w,[-1,0,1])/(2*sum(w));gx=correlate(I,k,mode='constant')[mask];gy=correlate(I,k.T,mode='constant')[mask];m=np.hypot(gx,gy);e=np.abs(np.degrees(np.arctan2(gy*np.cos(t)-gx*np.sin(t),gx*np.cos(t)+gy*np.sin(t))));q=np.array(r[key]['samples']);assert np.array_equal(q[:,0],np.flatnonzero(mask.ravel()))
  err=np.max(abs(q[:,1:3]-np.stack([gx,gy],axis=1)));maxerr=max(maxerr,err);assert err<1e-11;assert np.max(abs(q[:,3]-e))<1e-10;assert m.min()>1e-9 and r[key]['zero']==0
  assert abs(e.mean()-r[key]['mean'])<1e-10 and abs(np.sort(e)[math.ceil(.95*len(e))-1]-r[key]['p95'])<1e-10 and abs(e.max()-r[key]['max'])<1e-10
 d=r['scharr']['mean']-r['sobel']['mean'];win[r['noise']][0 if d<-1e-10 else 1 if d>1e-10 else 2]+=1
print('cases',len(a),'max independent gradient difference',maxerr,'Scharr better/worse/tie by noise',win)
for r in a:
 if r['deg']==20 and r['width']==.6 and r['seed']==7:print('20deg width.6 seed7 noise',r['noise'],'mean',r['sobel']['mean'],r['scharr']['mean'],'p95',r['sobel']['p95'],r['scharr']['p95'])
