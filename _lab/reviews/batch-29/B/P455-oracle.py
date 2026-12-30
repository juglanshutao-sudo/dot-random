from pathlib import Path
import numpy as np, json,csv,math
data=json.loads(Path('evidence/raw.json').read_text())
rows=list(csv.DictReader(Path('evidence/metrics.csv').open()))
assert len(data)==24 and len(rows)==216;row=iter(rows)
x,y=np.meshgrid(np.arange(48)+.5,np.arange(48)+.5);pts=np.column_stack((x.ravel(),y.ravel()))
decrease=[]
for z in data:
 k,seed=z['k'],z['seed'];pool=list(range(48**2));s=seed;centers=[]
 for i in range(k):
  s=(1664525*s+1013904223)%2**32;j=i+s*(len(pool)-i)//2**32
  pool[i],pool[j]=pool[j],pool[i];centers.append((pool[i]%48+.5,pool[i]//48+.5))
 centers=np.asarray(centers);assert len(z['steps'])==9
 errors=[]
 for i,v in enumerate(z['steps']):
  assert v['iteration']==i and np.max(np.abs(centers-v['centers']))<1e-12
  D=((pts[:,None,:]-centers[None,:,:])**2).sum(axis=-1);mind=D.min(axis=1)
  labels=(D<=mind[:,None]+1e-10).argmax(axis=1)
  counts=np.bincount(labels,minlength=k);assert counts.tolist()==v['counts']
  mse=D[np.arange(len(pts)),labels].mean()/48**2;cv=counts.std()/counts.mean()
  assert abs(mse-v['mse'])<2e-14 and abs(cv-v['cv'])<2e-14
  if errors:assert mse<=errors[-1]+1e-14
  errors.append(mse)
  c=next(row);assert [int(c[a]) for a in ('points','seed','iteration','min_cells','max_cells')]==[k,seed,i,int(counts.min()),int(counts.max())]
  assert max(abs(float(c[a])-b) for a,b in [('mse_normalized',mse),('rms_normalized',math.sqrt(mse)),('cell_area_cv',cv)])<2e-14
  centers=np.asarray([pts[labels==j].mean(axis=0) if counts[j] else centers[j] for j in range(k)])
 decrease.append((errors[0]-errors[-1])/errors[0])
assert len(set((z['k'],z['seed'])for z in data))==24
print('PASS 216 independent raster Voronoi distance-matrix assignments, first tie, cell counts, mean-centroid updates, MSE/CV and CSV parity, objective nonincrease in all 24 runs')
print('Relative initial-final energy improvement range',min(decrease),max(decrease))
