import sys,json,math,subprocess,itertools
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text());assert len(arc)==3
mask=2**32-1
def rand(seed,n):
 a=seed&mask;out=[]
 for _ in range(n):
  a=(a+0x6D2B79F5)&mask
  t=((a^(a>>15))*(1|a))&mask
  t=(((t+((t^(t>>7))*(61|t)))&mask)^t)&mask
  out.append((t^(t>>14))/2**32)
 return np.asarray(out)
def sample(seed,m,mode):
 xy=rand(seed if mode=='uniform' else seed^0x9e3779b9,2*m*m).reshape(-1,2)
 if mode=='stratified':
  ids=np.arange(m*m);xy=(xy+np.column_stack((ids%m,ids//m)))/m
 inside=np.sum(xy*xy,axis=1)<=1;hits=int(inside.sum());est=4*hits/(m*m)
 return xy,inside,dict(n=m*m,hits=hits,estimate=est,error=est-math.pi)
def stats(err):
 a=np.sort(abs(np.asarray(err)))
 return dict(rmse=float(np.sqrt(np.mean(a*a))),mae=float(a.mean()),p95=float(a[math.ceil(.95*len(a))-1]),max=float(a[-1]))
def check(d,r):
 for k,v in r.items():assert abs(d[k]-v)<1e-13,(k,d[k],v)
for row in arc:
 m=row['m'];assert len(row['rows'])==64
 E={mode:[] for mode in ['uniform','stratified']}
 for a in row['rows']:
  for mode in E:
   xy,ins,ref=sample(a['seed'],m,mode);check(a[mode],ref);E[mode].append(ref['error'])
   if a['seed']==0:
    example=row['example'][mode]
    check(example,ref)
    assert np.array_equal(xy,np.array([[v['x'],v['y']] for v in example['points']]))
    assert np.array_equal(ins,[v['inside'] for v in example['points']])
 for mode in E:check(row[mode],stats(E[mode]))
 wins=sum(abs(b)<abs(a) for a,b in zip(E['uniform'],E['stratified']));assert row['wins']==wins
 print('m',m,'RMSE',stats(E['uniform'])['rmse'],stats(E['stratified'])['rmse'],'stratified wins',wins)
cases=list(itertools.product([0,1,2**32-1],[1,2,7,128],['uniform','stratified']))
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>m.sample(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for (seed,m,mode),a in zip(cases,out):
 xy,ins,ref=sample(seed,m,mode);check(a,ref)
 assert np.array_equal(xy,[[v['x'],v['y']] for v in a['points']]) and np.array_equal(ins,[v['inside'] for v in a['points']])
print('192 archived seed/grid pairs x2, plus24 extra sample maps: exact RNG coordinates, membership, hits, errors and ensemble stats')
