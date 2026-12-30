import sys,json,subprocess,collections,itertools,xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);D=[(1,0),(-1,0),(0,1),(0,-1)]
def norm(s):
 a=min(x for x,y in s);b=min(y for x,y in s);return tuple(sorted((x-a,y-b) for x,y in s))
def free(s):
 return min(norm([(i*x,j*y) if not swap else (i*y,j*x) for x,y in s]) for i,j,swap in itertools.product([-1,1],[-1,1],[0,1]))
fixed={((0,0),)}
for n in range(2,7):
 fixed={norm([*s,(x+dx,y+dy)]) for s in fixed for x,y in s for dx,dy in D if (x+dx,y+dy) not in s}
shapes={free(s) for s in fixed};assert len(fixed)==216 and len(shapes)==35
def fold(s):
 # Oriented 3D frame propagated via discrete Rodrigues rotation about hinge line.
 s=set(s);root=min(s);R={root:np.eye(3,dtype=int)};q=collections.deque([root]);conflict=False;edges=0
 while q:
  x,y=q.popleft();frame=R[(x,y)]
  for dx,dy in D:
   o=(x+dx,y+dy)
   if o not in s:continue
   edges+=1
   axis=(frame[:,1]*dx if dx else -frame[:,0]*dy)
   # +90 degree rotation around axis -> maps outward normal across hinge.
   Z=np.column_stack([np.cross(axis,frame[:,i])+axis*np.dot(axis,frame[:,i]) for i in range(3)])
   if o in R:
    if not np.array_equal(R[o],Z):conflict=True
   else:R[o]=Z;q.append(o)
 normals={tuple(v[:,2]) for v in R.values()}
 return not conflict and edges==10 and len(normals)==6,edges//2,len(normals),conflict
js="const m=require(process.argv[1]);console.log(JSON.stringify(m.generate().map(s=>({s,r:m.fold(s),svg:m.svg(s,40)}))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
assert {free([tuple(x) for x in row['s']]) for row in out}==shapes
valid=0
for row in out:
 s=[tuple(x) for x in row['s']];ok,edges,normals,conflict=fold(s);got=row['r']
 assert ok==got['valid'] and edges==got['edges']
 if not conflict:assert normals==got['unique']
 if ok:
  valid+=1;tree=ET.fromstring(row['svg']);ns='{http://www.w3.org/2000/svg}';lines=tree.findall(ns+'line');rects=tree.findall(ns+'rect')
  assert len(rects)==6 and all(r.get('width')=='40' and r.get('height')=='40' for r in rects)
  assert sum('stroke-dasharray' in x.attrib for x in lines)==5 and sum('stroke-dasharray' not in x.attrib for x in lines)==14
assert valid==11
print('216 fixed, 35 free hexominoes independently generated; signed rotation hinge validation 11 valid/24 invalid; all valid SVG 5 folds+14 cuts, 40mm')
