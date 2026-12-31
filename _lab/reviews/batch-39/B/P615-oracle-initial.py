import gzip,json,hashlib,itertools,math,numpy as np
from pathlib import Path
from fractions import Fraction
def orient(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def dist2(p,a,b):
 v=[b[i]-a[i]for i in range(2)];u=[p[i]-a[i]for i in range(2)];l=sum(x*x for x in v)
 if l==0:return Fraction(sum(x*x for x in u))
 t=max(0,min(1,Fraction(sum(x*y for x,y in zip(u,v)),l)))
 return sum((x-t*y)**2 for x,y in zip(u,v))
def crossed(p):
 return sum(orient(a,b,c)*orient(a,b,d)<0 and orient(c,d,a)*orient(c,d,b)<0 for i,(a,b)in enumerate(zip(p,p[1:]))for j,(c,d)in enumerate(zip(p,p[1:]))if j>=i+2)
def check(q):
 p=q['p'];k=q['k'];v=list(range(len(p)));floor=0;vc=0
 while len(v)>k:
  vals=[(max(floor,abs(orient(p[v[j-1]],p[v[j]],p[v[j+1]]))),v[j],j)for j in range(1,len(v)-1)]
  vc+=len(vals);floor,_,i=min(vals);v.pop(i)
 r=[0,len(p)-1];rc=0
 while len(r)<k:
  opts=[(-dist2(p[i],p[x],p[y]),i)for x,y in zip(r,r[1:])for i in range(x+1,y)]
  rc+=len(opts);_,i=min(opts);r=sorted(r+[i])
 assert q['originalCross']==crossed(p)
 for key,ids,cnt in [('vw',v,vc),('rdp',r,rc)]:
  z=q[key];assert z['keep']==ids and z['checks']==cnt and z['cross']==crossed([p[i]for i in ids])
  err=[math.sqrt(min(dist2(x,p[i],p[j])for i,j in zip(ids,ids[1:])))for x in p]
  assert abs(z['max']-max(err))<1e-10 and abs(z['mean']-sum(err)/len(err))<1e-10
if __name__=='__main__':
 raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw-sha256.txt').read_text().strip()
 r=json.loads(raw)
 for q in r:check(q)
 print('PASS',len(r),'archived equal-budget paths, independent rational distance/area/tie order/crossing and point-segment max/mean')
