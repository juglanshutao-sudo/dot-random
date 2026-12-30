from pathlib import Path
import json,csv,sys,math
import numpy as np
from scipy.ndimage import distance_transform_edt
p=Path(sys.argv[1]);stats=json.loads((p/'evidence/experiment.json').read_text())['rows'];pixels=list(csv.DictReader((p/'evidence/pixels.csv').open()))
assert len(stats)==36 and len(pixels)==20736
groups={}
for r in pixels:groups.setdefault((int(r['seed']),int(r['kind'])),[]).append(r)
assert len(groups)==36
tot=[0,0,0,0];maxdelta=0.
for s in stats:
 g=groups[s['seed'],s['kind']];assert len(g)==576
 mask=np.zeros((24,24),bool);raw=np.zeros((3,24,24))
 for r in g:
  x=int(r['x']);y=int(r['y']);mask[y,x]=bool(int(r['source']));raw[:,y,x]=[float(r[k]) for k in ('exact','c34','octile')]
 exact=distance_transform_edt(~mask)
 # Closed form shortest grid path for axis cost1, diagonal d<=2, any source.
 pos=np.indices((24,24)).reshape(2,-1).T
 source=np.argwhere(mask)
 diff=np.abs(pos[:,None,:]-source[None,:,:]);a=diff.max(axis=2);b=diff.min(axis=2)
 fields=[exact,(a+((4/3)-1)*b).min(axis=1).reshape(24,24),(a+(math.sqrt(2)-1)*b).min(axis=1).reshape(24,24)]
 maxdelta=max(maxdelta,np.abs(raw-np.array(fields)).max());assert np.max(np.abs(raw-np.array(fields)))<1e-12
 assert s['sources']==int(mask.sum()) and s['sampleN']==int((~mask).sum())
 assert s['exactChecks']==576*mask.sum() and s['chamferChecks']==4*24*23+4*23**2
 for name,mat in zip(('34','Oct'),fields[1:]):
  d=(mat-exact)[~mask]
  metrics={'mae':np.mean(np.abs(d)),'rmse':np.sqrt(np.mean(d*d)),'max':max(abs(d)),'min':min(0,min(d)),'over':int((d>1e-9).sum()),'under':int((d< -1e-9).sum()),'equal':int((abs(d)<=1e-9).sum())}
  for k,v in metrics.items():assert abs(s[k+name]-v)<1e-10,(s,k,v)
 tot[0]+=s['sampleN'];tot[1]+=s['under34'];tot[2]+=s['underOct'];tot[3]+=s['mae34']<s['maeOct']
print('20736 pixel distances independently checked with SciPy EDT and closed-form two weighted grid metrics; max discrepancy',maxdelta,'background, 3-4 under, octile under, lower MAE images',tot)
