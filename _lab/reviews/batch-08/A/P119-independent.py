import sys,json,csv,math,subprocess
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text())['rows'];assert len(arc)==36
pixels=list(csv.DictReader((p/'evidence/pixels.csv').open()));assert len(pixels)==20736;summary=list(csv.DictReader((p/'evidence/summary.csv').open()));assert len(summary)==36
N=24;yy,xx=np.indices((N,N));coord=np.column_stack([yy.ravel(),xx.ravel()])
def mask(kind,seed):
 def rand():
  nonlocal seed;seed=(1664525*seed+1013904223)%2**32;return seed/2**32
 a=np.zeros((N,N),bool)
 if kind==0:
  for _ in range(7):a.ravel()[int(rand()*N*N)]=True
 elif kind==1:
  cx=5+rand()*12;cy=5+rand()*12;r=2+rand()*4;a=(xx-cx)**2+(yy-cy)**2<=r*r
 else:
  x=2+int(rand()*7);y=2+int(rand()*6);a=((xx>=x)&(xx<x+4)&(yy>=y)&(yy<y+13))|((xx>=x)&(xx<x+12)&(yy>=y+10)&(yy<y+13))
 return a
def ref(m):
 sources=np.argwhere(m);d=distance_transform_edt(~m).ravel()
 delta=abs(coord[:,None,:]-sources[None,:,:]);a=delta.max(axis=2);b=delta.min(axis=2)
 return [d, (a+b/3).min(axis=1), (a+(math.sqrt(2)-1)*b).min(axis=1)]
def metrics(ex,ap):
 e=ap[ex!=0]-ex[ex!=0]
 return dict(mae=np.mean(abs(e)),rmse=np.sqrt(np.mean(e*e)),max=max(abs(e)),min=min(0,min(e)),over=sum(e>1e-9),under=sum(e< -1e-9),equal=sum(abs(e)<=1e-9))
worst=0
for i,row in enumerate(arc):
 m=mask(row['kind'],row['seed']);ex,c,octile=ref(m)
 assert row['sources']==int(m.sum()) and row['exactChecks']==N*N*m.sum() and row['sampleN']==N*N-m.sum()
 assert row['chamferChecks']==2*(N*(N-1)+(N-1)*N+2*(N-1)**2)
 for tail,a in [('34',c),('Oct',octile)]:
  for k,v in metrics(ex,a).items():assert abs(row[k+tail]-v)<1e-10,(k,v,row[k+tail])
 for j,r in enumerate(pixels[i*N*N:(i+1)*N*N]):
  assert int(r['seed'])==row['seed'] and int(r['kind'])==row['kind'] and int(r['x'])==j%N and int(r['y'])==j//N and int(r['source'])==m.ravel()[j]
  for k,v in [('exact',ex[j]),('c34',c[j]),('octile',octile[j])]:
   delta=abs(float(r[k])-v);worst=max(worst,delta);assert delta<1e-12
 assert all(float(summary[i][k])==v for k,v in row.items())
cases=[]
for seed in [0,2**32-1]:
 for kind in range(3):cases.append(mask(kind,seed))
a=np.zeros((24,24),bool);a[0,0]=True;cases.append(a)
a=np.ones((24,24),bool);a[23,23]=False;cases.append(a)
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(v=>[m.exact(v).d,m.chamfer(v,4/3).d,m.chamfer(v,Math.SQRT2).d])))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps([a.ravel().astype(int).tolist() for a in cases]).encode()))
for a,v in zip(cases,out):assert np.allclose(ref(a),v,rtol=0,atol=1e-12)
print('36 archived masks, 20736 pixels, 8 extra extreme masks; independent SciPy EDT and exact weighted-grid closed form; max abs',worst)
print('3–4 low error groups',sum(r['mae34']<r['maeOct']-1e-9 for r in arc),'vs octile',sum(r['maeOct']<r['mae34']-1e-9 for r in arc),'under',sum(r['under34'] for r in arc),sum(r['underOct'] for r in arc))
