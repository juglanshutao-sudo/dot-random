import sys,hashlib,json,subprocess,math,random,runpy
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=runpy.run_path(str(Path(__file__).with_name('math-oracles.py')));null=L['null'];pd=L['projective_dist'];rng=random.Random(792)
cases=[]
for i in range(140):
 O=[rng.uniform(-4,4),rng.uniform(-4,4)];ks=[rng.uniform(.15,2.5) for _ in range(3)];cases.extend([['finite',O,ks,0],['parallel',O,ks,0]])
cases.extend([['finite',[0,0],[.6,.6,.6],0],['parallel',[0,0],[.8,.8,.8],0],['finite',[0,0],[.6,1.4,.8],.4],['finite',[0,0],[1,1,1],0]])
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(v=>m.construct(...v))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases)]));mx=0;inf=0
for i,((mode,O,ks,drift),z) in enumerate(zip(cases,out)):
 if i==len(cases)-1:assert not z['valid'];continue
 assert z['valid'];A=np.column_stack([z['A'],np.ones(3)]);B=np.column_stack([z['B'],np.ones(3)])
 expect=np.array([O+np.array(k)*(x-O) if mode=='finite' else x+np.array([k,.45*k]) for x,k in zip(A[:,:2],ks)]);expect[2,0]+=drift;assert np.allclose(B[:,:2],expect)
 joined=[null([a,b]) for a,b in zip(A,B)];sides=[[null([a[j],a[(j+1)%3]]) for j in range(3)] for a in [A,B]]
 intersections=[null([a,b]) for a,b in zip(*sides)]
 for a,b in zip(joined,z['joined']):assert pd(a,b)<1e-10
 for a,b in zip(intersections,z['points']):assert pd(a,b['h'])<1e-9
 c=np.asarray(z['center']['h']);line=np.asarray(z['axis'])
 res=max(abs(np.asarray(joined)@c));ar=max(abs(np.asarray(intersections)@line));assert abs(res-z['centerResidual'])<1e-9 and abs(ar-z['axisResidual'])<1e-9
 if not drift:
  axis=null(intersections);center=null(joined);mx=max(mx,pd(axis,line),pd(center,c));assert pd(axis,line)<1e-8 and pd(center,c)<1e-8
  assert z['perspective'] and z['center']['infinite']==(mode=='parallel') and z['axisInfinite']==(len(set(ks))==1)
  expected_center=np.array([O[0],O[1],1.]) if mode=='finite' else np.array([1,.45,0])
  assert pd(c,expected_center)<1e-8
  inf+=int(z['center']['infinite'])+int(z['axisInfinite'])
 else:
  assert not z['perspective'] and abs(np.linalg.det(np.array(joined)))>1e-5 and abs(np.linalg.det(np.array(intersections)))>1e-5
print(len(cases),'fresh constructions; independent SVD projective line/point nullspaces, incidence, finite/infinite central/axis cases and drift; max homogeneous disagreement',mx,'infinite center/axis',inf)
