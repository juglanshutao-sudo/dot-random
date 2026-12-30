from pathlib import Path
import json,sys,numpy as np
rows=json.loads((Path(sys.argv[1])/'evidence/experiment.json').read_text());assert len(rows)==40
q=np.array([(x,y) for x in range(1,120,2) for y in range(1,120,2)],dtype=np.int64)
def area(p):
 a=np.array(p);b=np.roll(a,-1,axis=0);return int(np.sum(a[:,0]*b[:,1]-a[:,1]*b[:,0]))
def locate(poly):
 a=np.array(poly,dtype=np.int64)*4;b=np.roll(a,-1,axis=0);w=np.zeros(len(q),dtype=int);on=np.zeros(len(q),dtype=bool)
 for v,z in zip(a,b):
  delta=z-v;cross=delta[0]*(q[:,1]-v[1])-delta[1]*(q[:,0]-v[0]);on|=(cross==0)&(q[:,0]>=min(v[0],z[0]))&(q[:,0]<=max(v[0],z[0]))&(q[:,1]>=min(v[1],z[1]))&(q[:,1]<=max(v[1],z[1]));w+=((v[1]<=q[:,1])&(z[1]>q[:,1])&(cross>0));w-=((v[1]>q[:,1])&(z[1]<=q[:,1])&(cross<0))
 return on,w!=0
bad={'ear':0,'fan':0}
for r in rows:
 assert r['area2']==abs(area(r['p']))
 bound,inside=locate(r['p'])
 for t in r['e']+r['f']:bound|=locate(t)[0]
 for method,ts in [('ear',r['e']),('fan',r['f'])]:
  bnd=bound.copy();count=np.zeros(len(q),dtype=int)
  for t in ts:
   a,b=locate(t);bnd|=a;count+=b.astype(int)
  valid=~bnd;ain=inside&valid;aout=~inside&valid;v=[area(t) for t in ts]
  actual=dict(n=len(ts),area2=sum(map(abs,v)),signed2=sum(v),nonpositive=sum(x<=0 for x in v),zero=sum(x==0 for x in v),inside=int(ain.sum()),gap=int((ain&(count==0)).sum()),overlap=int((ain&(count>1)).sum()),outside=int((aout&(count>0)).sum()),skipped=int(bnd.sum()),sampled=int(valid.sum()))
  assert actual==r[method],(r['id'],method,actual,r[method]);bad[method]+=bool(actual['gap']+actual['overlap']+actual['outside'])
  if method=='ear':assert len(ts)==len(r['p'])-2 and actual['area2']==r['area2'] and not actual['nonpositive'] and all(tuple(a) in map(tuple,r['p']) for t in ts for a in t)
print('40 polygons × 2 triangulations × 3600 integer grid points; independent winding number oracle and signed/absolute area all exact; anomaly',bad)
