import sys,json,subprocess,math,itertools
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
p=Path(sys.argv[1]);cases=[dict(yaw=y,pitch=z,height=h,distance=d,focal=f,width=w,boxHeight=b) for y,z,h,d,f,w,b in itertools.product([-35,0,35],[-15,0,15],[-1,2,4],[7,14],[180,380],[1,5],[1,4])]
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>{let c=m.camera(x),mesh=m.model(x.width,x.boxHeight,3);return {c,mesh,v:m.view(mesh,c)}})))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps(cases).encode()))
worst=0
for a,d in zip(cases,out):
 # Construct basis via rotation composition independently (yaw about global Y; pitch about camera X).
 R=Rotation.from_euler('y',a['yaw'],degrees=True).as_matrix()@Rotation.from_euler('x',-a['pitch'],degrees=True).as_matrix()
 eye=np.array([-a['distance']*math.sin(math.radians(a['yaw'])),a['height'],-a['distance']*math.cos(math.radians(a['yaw']))]);assert np.allclose(eye,d['c']['eye'],atol=1e-14)
 center=np.array([360,250]);f=a['focal'];v=np.array(d['mesh']['v'])
 assert np.allclose(R.T@R,np.eye(3),atol=1e-14) and abs(np.linalg.det(R)-1)<1e-14
 got=np.array([d['c'][k] for k in ['right','up','forward']]).T
 assert np.allclose(got,R,atol=1e-14)
 coords=(v-eye)@R
 assert np.all(coords[:,2]>0)
 xy=center+f*coords[:,:2]*[1,-1]/coords[:,2,None]
 err=np.max(abs(xy-np.array(d['v']['points'])[:,:2]));worst=max(worst,float(err));assert err<1e-10
 assert np.allclose(coords[:,2],np.array(d['v']['points'])[:,2])
 for k,dir in enumerate(np.eye(3)):
  s=dir@R;vp=d['v']['vps'][k]
  if abs(s[2])<1e-8:assert vp is None;continue
  exp=center+f*s[:2]*[1,-1]/s[2];assert np.allclose(exp,vp,atol=1e-9,rtol=1e-12)
  for edge in d['mesh']['edges']:
   if edge['axis']!=k:continue
   m,n=xy[edge['a']],xy[edge['b']]
   cross=np.cross(np.r_[n-m,0],np.r_[exp-m,0])[2];assert abs(cross)<1e-7
 # Visible faces: compare camera eye to axis-aligned box slabs, independent of camera orientation.
 vis=set()
 if eye[2]<0:vis.add((0,0,-1))
 if eye[2]>3:vis.add((0,0,1))
 if eye[0]<-a['width']/2:vis.add((-1,0,0))
 if eye[0]>a['width']/2:vis.add((1,0,0))
 if eye[1]>a['boxHeight']:vis.add((0,1,0))
 if eye[1]<0:vis.add((0,-1,0))
 assert vis==set(tuple(x['n']) for x in d['v']['visible'])
 assert abs(d['c']['horizon']-(250+f*math.tan(math.radians(a['pitch']))))<1e-10
print(len(cases),'camera parameter corner configurations: independently composed rotations, all 8 projections, axis VP/edge collinearity/face culling/horizon matched; max pixel error',worst)
