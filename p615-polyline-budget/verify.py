import json,math
from fractions import Fraction as F
from pathlib import Path
def xy(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def dist(p,a,b):
 u=(p[0]-a[0],p[1]-a[1]);v=(b[0]-a[0],b[1]-a[1]);l=sum(x*x for x in v);t=sum(x*y for x,y in zip(u,v));t=F(0)if not l else max(F(0),min(F(1),F(t,l)));return sum((x-t*y)**2 for x,y in zip(u,v))
def crossing(p):
 n=0
 for i in range(len(p)-1):
  for j in range(i+2,len(p)-1):
   a,b,c,d=p[i],p[i+1],p[j],p[j+1]
   n+=(xy(a,b,c)*xy(a,b,d)<0 and xy(c,d,a)*xy(c,d,b)<0)
 return n
a=json.loads(Path('evidence/raw.json').read_text());maxerr=0
for d in a:
 p=d['p'];k=d['k'];keep=set(range(len(p)));floor=0;vc=0
 while len(keep)>k:
  s=sorted(keep);a1=[(max(floor,abs(xy(p[l],p[m],p[r]))),m)for l,m,r in zip(s,s[1:],s[2:])];vc+=len(a1);floor,i=min(a1);keep.remove(i)
 assert sorted(keep)==d['vw']['keep'] and vc==d['vw']['checks']
 keep={0,len(p)-1};rc=0
 while len(keep)<k:
  s=sorted(keep);cand=[(dist(p[j],p[l],p[r]),-j)for l,r in zip(s,s[1:]) for j in range(l+1,r)];rc+=len(cand);keep.add(-max(cand)[1])
 assert sorted(keep)==d['rdp']['keep'] and rc==d['rdp']['checks']
 assert crossing(p)==d['originalCross']
 for m in ['vw','rdp']:
  q=[p[i]for i in d[m]['keep']];err=[math.sqrt(min(dist(x,y,z)for y,z in zip(q,q[1:])))for x in p];assert crossing(q)==d[m]['cross'];e=max(abs(max(err)-d[m]['max']),abs(sum(err)/len(err)-d[m]['mean']));maxerr=max(e,maxerr);assert e<1e-10
print('cases',len(a),'max independent metric error',maxerr)
for d in a:
 if d['k']==8:print(d['name'],'original crossings',d['originalCross'],'VW',d['vw'],'RDP',d['rdp'])
print('cross-count changes VW/RDP',sum(d['vw']['cross']!=d['originalCross']for d in a),sum(d['rdp']['cross']!=d['originalCross']for d in a))
