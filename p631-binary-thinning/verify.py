import gzip,json,hashlib,numpy as np
from pathlib import Path
from scipy.ndimage import label,convolve
raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw-sha256.txt').read_text().strip()
a=json.loads(raw);changes={'zs':0,'gh':0};subs=0
for r in a:
 n=r['n'];x=np.array(r['mask']).reshape(n,n).astype(bool)
 def measure(x):
  near=convolve(x.astype(int),np.array([[1,1,1],[1,0,1],[1,1,1]]),mode='constant')
  return dict(count=int(x.sum()),end=int((x&(near==1)).sum()),isolated=int((x&(near==0)).sum()),components=label(x,np.ones((3,3)))[1],holes=label(~np.pad(x,1))[1]-1)
 assert measure(x)==r['metrics'][0]
 for j,v in enumerate(r['subs']):
  y=np.pad(x,1);p2=y[:-2,1:-1];p3=y[:-2,2:];p4=y[1:-1,2:];p5=y[2:,2:];p6=y[2:,1:-1];p7=y[2:,:-2];p8=y[1:-1,:-2];p9=y[:-2,:-2];p=[p2,p3,p4,p5,p6,p7,p8,p9];k=j%2
  if r['method']=='zs':
   B=np.sum(p,axis=0);A=np.sum([~p[i]&p[(i+1)%8]for i in range(8)],axis=0)
   delete=(B>=2)&(B<=6)&(A==1)&(~(p2&p4&p6)&~(p4&p6&p8)if not k else ~(p2&p4&p8)&~(p2&p6&p8))
  else:
   C=np.sum([~p2&(p3|p4),~p4&(p5|p6),~p6&(p7|p8),~p8&(p9|p2)],axis=0)
   N1=np.sum([p9|p2,p3|p4,p5|p6,p7|p8],axis=0);N2=np.sum([p2|p3,p4|p5,p6|p7,p8|p9],axis=0);N=np.minimum(N1,N2);m=(p6|p7|~p9)&p8 if not k else (p2|p3|~p5)&p4
   delete=(C==1)&(N>=2)&(N<=3)&~m
  x=x&~delete;assert np.array_equal(x.ravel(),v);subs+=1
  if k:assert np.array_equal(x.ravel(),r['frames'][j//2+1]);assert measure(x)==r['metrics'][j//2+1]
 start,end=r['metrics'][0],r['metrics'][-1];changes[r['method']]+=int((start['components'],start['holes'])!=(end['components'],end['holes']))
 print(n,r['type'],r['method'],'cycles',len(r['frames'])-1,start,'->',end)
print('cases',len(a),'subiteration exact matches',subs,'topology metric changes',changes)
