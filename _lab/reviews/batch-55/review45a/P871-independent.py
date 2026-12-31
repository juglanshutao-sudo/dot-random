from pathlib import Path
import sys,hashlib,json,gzip,subprocess,math
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
degree=math.pi/180
def gen(d):
 n=d['n'];mid=(n-1)/2;R=d['rho'];theta=d['theta']*degree;seed=d['seed'];a=[]
 for y in range(n):
  for x in range(n):
   v=30+190*min(1,max(0,((x-mid)*math.cos(theta)+(y-mid)*math.sin(theta)-R+1)/2));seed=(1664525*seed+1013904223)&0xffffffff
   a.append(math.floor(min(255,max(0,v+d['noise']*(2*seed/2**32-1)))+.5))
 return np.array(a).reshape(n,n)
def vote(X,Y,angle,n,tolerance):
 radius=math.ceil(math.sqrt(2)*(n-1)/2)+1;A=[]
 for t in range(36):
  phi=5*t;dif=abs((angle-phi+90)%180-90);ok=dif<=tolerance
  j=np.floor(X[ok]*math.cos(phi*degree)+Y[ok]*math.sin(phi*degree)+.5).astype(int)+radius
  A.append(np.bincount(j,minlength=2*radius+1).tolist())
 arr=np.array(A);peak=None
 if arr.max()>0:
  row,col=np.unravel_index(arr.argmax(),arr.shape);peak=dict(theta=int(row*5),rho=int(col-radius),votes=int(arr.max()))
 return dict(A=A,R=radius,count=int(arr.sum()),peak=peak)
def audit(d):
 a=gen(d);np.testing.assert_array_equal(a.ravel(),d['img']);n=d['n'];gx=a[1:-1,2:]-a[1:-1,:-2];gy=a[2:,1:-1]-a[:-2,1:-1]
 ok=gx*gx+gy*gy>=45*45;Y,X=np.where(ok);X=X+1-(n-1)/2;Y=Y+1-(n-1)/2;ang=(np.degrees(np.arctan2(gy[ok],gx[ok]))+360)%180
 for e,x,y,h,v,t in zip(d['es'],X,Y,gx[ok],gy[ok],ang):
  assert e['x']==x and e['y']==y and e['gx']==h and e['gy']==v and abs(e['angle']-t)<1e-9
 assert len(X)==len(d['es'])
 for i,(name,tol) in enumerate([('full',180),('guided',d['tolerance'])]):
  z=vote(X,Y,ang,n,tol)
  assert z==d[name],(d['theta'],d['noise'],name)
  P=z['peak'];m=d['metrics'][i]
  if not P:assert m is None;continue
  angle=abs((P['theta']-d['theta']+90)%180-90)
  dth=(P['theta']-d['theta'])*degree
  # analytic projection of true line samples onto estimate normal, no point-vector recomputation
  err=np.mean([abs(d['rho']*math.cos(dth)+x*math.sin(dth)-P['rho']) for x in [-10,0,10]])
  assert abs(err-m['lineMAE'])<1e-10 and angle==m['angle']
 return d['metrics']
if __name__=='__main__':
 raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0];D=json.loads(raw);assert len(D)==72
 v=[audit(d) for d in D];better=sum(a and b and b['lineMAE']<a['lineMAE']-1e-9 for a,b in v);worse=sum(a and b and b['lineMAE']>a['lineMAE']+1e-9 for a,b in v)
 print('72 fresh raw regeneration and exact edge/vote/histogram/peak/line metrics; guided better/worse',better,worse)
 # directly new edge sets, including zero votes & orientations across 0/180 seam.
 cases=[([],17,2),([dict(x=1.25,y=2.125,gx=0,gy=1,angle=179.9),dict(x=-1.25,y=-2.125,gx=1,gy=0,angle=.1)],17,2),
 ([dict(x=float(x),y=float(y),gx=1,gy=1,angle=45) for x,y in [(0,0),(1,-1),(-2,2),(2,-2)]],17,0)]
 js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([a,n,t])=>m.vote(a,n,t))))"
 O=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases)]))
 for (es,n,t),d in zip(cases,O):
  assert d==vote(np.array([e['x'] for e in es]),np.array([e['y'] for e in es]),np.array([e['angle'] for e in es]),n,t)
 print('three additional direct vote cases empty/wrapped-angle/exact gradient')
