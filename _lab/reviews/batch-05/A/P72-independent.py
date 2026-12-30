import sys,json,subprocess,random,math
from pathlib import Path
p=Path(sys.argv[1]);r=random.Random(731)
cases=[]
for n in range(0,61,3):
 coords=r.sample([(x,y,z) for x in range(8) for y in range(8) for z in range(8)],n)
 for rot in range(4):cases.append([[dict(x=x,y=y,z=z,color='#e6b66c') for x,y,z in coords],rot])
# All six signed neighbors around center and a dense solid.
for c in [[(3,3,3),(2,3,3),(4,3,3),(3,2,3),(3,4,3),(3,3,2),(3,3,4)],[(x,y,z) for x in range(3) for y in range(3) for z in range(3)]]:
 for rot in range(4):cases.append([[dict(x=x,y=y,z=z,color='#394c61') for x,y,z in c],rot])
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>m.scene(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps(cases).encode()))
def rotate(x,y,n):
 # center coordinates transform by repeated pi/2 rotation
 for i in range(n):x,y=7-y,x
 return x,y
def project(x,y,z):return 360+math.sqrt(3)*22*(x-y),258+22*(x+y-2*z)
for (blocks,rot),scene in zip(cases,out):
 U={(rotate(b['x'],b['y'],rot)+(b['z'],)):(b['x'],b['y'],b['z']) for b in blocks}
 ref={}
 for xyz,orig in U.items():
  x,y,z=xyz
  for axis,name in enumerate(['right','left','top']):
   neighbor=list(xyz);neighbor[axis]+=1
   if tuple(neighbor) in U:continue
   pts=[]
   for bits in range(8):
    if not bits>>axis&1:continue
    v=[xyz[i]+(bits>>i&1) for i in range(3)]
    pts.append(project(*v))
   ref[orig+(name,)]=pts
 assert len(scene)==len(ref)
 assert [f['depth'] for f in scene]==sorted(f['depth'] for f in scene)
 for f in scene:
  k=(f['x'],f['y'],f['z'],f['face']);pts=ref.pop(k)
  for point in f['points'].split():
   x,y=map(float,point.split(','));assert min(math.hypot(x-a,y-b) for a,b in pts)<.0008
 assert not ref
print(len(cases),'rotated scenes, all independently exposed positive-axis faces, projected points and depth order verified')
