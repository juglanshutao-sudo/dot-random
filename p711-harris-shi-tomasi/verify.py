import json,gzip,hashlib,numpy as np
raw=gzip.open('evidence/raw.json.gz','rb').read()
assert hashlib.sha256(raw).hexdigest()==open('evidence/raw-sha256.txt').read().split()[0]
data=json.loads(raw);mx=0
for d in data:
 n=32;im=np.array(d['image']).reshape(n,n);gx=np.zeros_like(im);gy=gx.copy()
 gx[1:-1,1:-1]=(im[1:-1,2:]-im[1:-1,:-2])/2
 gy[1:-1,1:-1]=(im[2:,1:-1]-im[:-2,1:-1])/2
 for y in range(3,29):
  for x in range(3,29):
   v=np.array([gx[y-2:y+3,x-2:x+3].flatten(),gy[y-2:y+3,x-2:x+3].flatten()]);M=v@v.T/25
   h=np.linalg.det(M)-.04*np.trace(M)**2;s=max(0,np.linalg.eigvalsh(M)[0])
   mx=max(mx,abs(h-d['h'][y*n+x]),abs(s-d['shi'][y*n+x]))
   assert abs(h-d['h'][y*n+x])<1e-12 and abs(s-d['shi'][y*n+x])<1e-12
print('NumPy independent tensor eigenvalue/determinant, 24*26*26 pixels; max abs diff',mx)
