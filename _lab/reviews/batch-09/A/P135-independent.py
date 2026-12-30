import sys,json,subprocess,csv,itertools
from pathlib import Path
import numpy as np
from scipy.ndimage import binary_erosion,binary_dilation
p=Path(sys.argv[1]);data=json.loads((p/'evidence/experiment.json').read_text());rows=data['rows'];assert len(rows)==288
def mask(kind,seed):
 def rand():
  nonlocal seed;seed=(1664525*seed+1013904223)%2**32;return seed/2**32
 cx,cy,r=5+rand()*21,4+rand()*15,4+rand()*6
 yy,xx=np.indices((24,32));a=np.array([rand() for _ in range(768)]).reshape(24,32)
 if kind==0:return a<.38
 if kind==1:return ((xx-cx)**2+(yy-cy)**2<r*r)|((xx<4)&(yy<10))
 return ((xx%9<4)&(yy%7<5))|(a<.04)
def ref(a,k,op,pad):
 f=binary_erosion if op=='erode' else binary_dilation
 return f(a,structure=np.ones((k,k),bool),border_value=pad)
for x in rows:
 a=mask(x['kind'],x['seed']);b=ref(a,x['k'],x['op'],x['pad'])
 assert x['inputOn']==int(a.sum()) and x['oneA']==x['oneB']==int(b.sum()) and x['dif']==0
 assert x['directCount']==768*x['k']**2 and x['separableCount']==768*2*x['k']
# Cross-check actual arrays for each archive case and 72 boundary cases, rather than counts only.
cases=[(mask(r['kind'],r['seed']),r['k'],r['op'],r['pad']) for r in rows]
extra=[np.zeros((24,32),bool),np.ones((24,32),bool)]
a=np.zeros((24,32),bool);a[0,0]=True;extra.append(a)
a=np.ones((24,32),bool);a[-1,-1]=False;extra.append(a)
for a,k,op,pad in itertools.product(extra,[1,3,9,31],['erode','dilate'],[0,1]):cases.append((a,k,op,pad))
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([v,k,op,pad])=>[m.morph(v,k,op,pad),m.morph(v,k,op,pad,true)])))"
for i in range(0,len(cases),48):
 batch=cases[i:i+48];out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps([[a.ravel().astype(int).tolist(),k,op,pad] for a,k,op,pad in batch]).encode()))
 for (a,k,op,pad),(b,c) in zip(batch,out):
  v=ref(a,k,op,pad).ravel()
  assert np.array_equal(b['out'],v) and np.array_equal(c['out'],v)
  assert b['count']==768*k*k and c['count']==768*2*k
csvrows=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(csvrows)==len(rows)
for a,b in zip(csvrows,rows):assert all((float(a[k])==v if isinstance(v,(int,float)) else a[k]==v) for k,v in b.items())
print('288 archived +',len(cases)-288,'border/constant/large-k cases; independent SciPy arrays exact both methods; archive counts and CSV exact')
print('pixels',len(rows)*768,'direct',sum(r['directCount'] for r in rows),'separable',sum(r['separableCount'] for r in rows))
