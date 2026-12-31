import numpy as np,json,gzip,math
ds=json.loads(gzip.open('evidence/raw.json.gz').read());improve=worse=tie=empty=0
for d in ds:
 n=d['n'];a=np.array(d['img']).reshape(n,n);gx=a[1:-1,2:]-a[1:-1,:-2];gy=a[2:,1:-1]-a[:-2,1:-1];m=np.hypot(gx,gy)>=45
 ys,xs=np.where(m);x=xs+1-(n-1)/2;y=ys+1-(n-1)/2;angles=np.degrees(np.arctan2(gy[m],gx[m]))%180
 assert len(x)==len(d['es'])
 for j,(name,tol) in enumerate([('full',180),('guided',d['tolerance'])]):
  b=d[name];R=b['R'];A=np.zeros((36,2*R+1),int)
  # angle bins via scalar math to match exact half tie semantics tolerance near floating boundaries
  for t in range(36):
   theta=5*t;diff=abs(angles-theta);include=np.minimum(diff,180-diff)<=tol+1e-10
   rho=np.floor(x[include]*math.cos(math.pi/180*theta)+y[include]*math.sin(math.pi/180*theta)+.5).astype(int)+R
   np.add.at(A[t],rho,1)
  assert np.array_equal(A,b['A']), (d['theta'],name)
  assert A.sum()==b['count']
  if not A.max():assert b['peak'] is None;continue
  t,k=np.unravel_index(np.argmax(A),A.shape);p=b['peak'];assert p=={'theta':int(5*t),'rho':int(k-R),'votes':int(A.max())}
  alpha=d['theta']*math.pi/180;beta=p['theta']*math.pi/180;normal=np.array([math.cos(alpha),math.sin(alpha)]);perp=np.array([-normal[1],normal[0]]);pts=normal*d['rho']+np.array([-10,0,10])[:,None]*perp
  err=np.mean(abs(pts@np.array([math.cos(beta),math.sin(beta)])-p['rho']));assert abs(err-d['metrics'][j]['lineMAE'])<1e-10
 if d['metrics'][1] is None:empty+=1;continue
 diff=d['metrics'][1]['lineMAE']-d['metrics'][0]['lineMAE'];improve+=diff<-1e-8;worse+=diff>1e-8;tie+=abs(diff)<=1e-8
print(len(ds),'cases exact votes, peak, count and line error; guided better/worse/tie/no peak',improve,worse,tie,empty)
assert worse>0
