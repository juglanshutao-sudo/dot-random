import numpy as np,json,gzip,itertools,random
ds=json.loads(gzip.open('evidence/raw.json.gz').read());better=worse=tie=0
def e(a):
 p=np.pad(a,1,mode='edge');return abs(p[1:-1,2:]-p[1:-1,:-2])+abs(p[2:,1:-1]-p[:-2,1:-1])
def optimum(E):
 # backward dynamic programming independent of forward author path
 d=E[-1].copy()
 for row in E[-2::-1]:
  q=np.pad(d.astype(float),1,constant_values=np.inf);d=row+np.minimum(np.minimum(q[:-2],q[1:-1]),q[2:])
 return min(d)
rng=random.Random(855)
for _ in range(80):
 E=np.array([[rng.randrange(20) for _ in range(4)] for _ in range(5)])
 brute=min(sum(E[i,x] for i,x in enumerate(p)) for p in itertools.product(range(4),repeat=5) if all(abs(i-j)<=1 for i,j in zip(p,p[1:])))
 assert optimum(E)==brute
for d in ds:
 a=np.array(d['img']);m=np.array(d['mask']);orig=m.copy()
 for s in d['carve']['history']:
  p=s['path'];E=e(a);assert all(abs(i-j)<=1 for i,j in zip(p,p[1:]));assert E[range(len(p)),p].sum()==s['cost']==optimum(E)
  a=np.stack([np.delete(row,x) for row,x in zip(a,p)]);m=np.stack([np.delete(row,x) for row,x in zip(m,p)])
 assert np.array_equal(a,d['carve']['img']) and np.array_equal(m,d['carve']['mask'])
 w=d['w']-d['k'];cols=((np.arange(w)+.5)*d['w']/w).astype(int);r=orig[:,cols];assert np.array_equal(r,d['resize']['mask']) and np.array_equal(np.array(d['img'])[:,cols],d['resize']['img'])
 for q,b in zip(d['metrics'],[m,r]):
  assert abs(q['widthMAE']-np.mean(abs(orig.sum(1)-b.sum(1))))<1e-10 and abs(q['areaRatio']-b.sum()/orig.sum())<1e-10
 diff=d['metrics'][0]['widthMAE']-d['metrics'][1]['widthMAE'];better+=diff<-1e-8;worse+=diff>1e-8;tie+=abs(diff)<=1e-8
print(len(ds),'full cases, 80 brute force tiny arrays, width error seam better/worse/tie',better,worse,tie)
assert better and worse
