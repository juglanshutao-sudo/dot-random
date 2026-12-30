import sys,json,csv,subprocess,math,random
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())['rows'];assert len(rows)==108
def generate(k,n,seed):
 def rand(m):
  nonlocal seed;seed=(1664525*seed+1013904223)%2**32;return (seed>>8)%m
 out=[]
 for i in range(n):
  if k==2:x=y=50;w=h=0
  else:
   if k==0:x,y=rand(101),rand(101)
   else:
    a,b=[(20,25),(50,50),(78,75)][i%3];x=a+rand(17)-8;y=b+rand(17)-8
   w,h=rand(10),rand(10)
  out.append(dict(x1=x,y1=y,x2=min(100,x+w),y2=min(100,y+h)))
 return out
def ref(a,s):
 n=len(a)
 if not n:return dict(pairs=[],tests=0,candidates=0,insertions=0,raw=0,buckets=0),dict(pairs=[],tests=0)
 lo=np.asarray([[v['x1'],v['y1']] for v in a]);hi=np.asarray([[v['x2'],v['y2']] for v in a]);i,j=np.triu_indices(n,1)
 overlap=(np.maximum(lo[i],lo[j])<=np.minimum(hi[i],hi[j])).all(axis=1)
 gl=np.floor(lo/s).astype(int);gh=np.floor(hi/s).astype(int)
 common=np.maximum(0,np.minimum(gh[i],gh[j])-np.maximum(gl[i],gl[j])+1)
 counts=common[:,0]*common[:,1];pairs=(i*n+j)[overlap].tolist()
 assert all(counts[overlap]>0)
 buckets={(x,y) for a,b in zip(gl,gh) for x in range(a[0],b[0]+1) for y in range(a[1],b[1]+1)}
 candidate=int(sum(counts>0));insert=int(np.prod(gh-gl+1,axis=1).sum())
 return dict(pairs=pairs,tests=candidate,candidates=candidate,insertions=insert,raw=int(counts.sum()),buckets=len(buckets)),dict(pairs=pairs,tests=n*(n-1)//2)
for r in rows:
 a=generate(r['kind'],r['n'],r['seed']);g,b=ref(a,r['size'])
 assert r['gridPairs']==r['brutePairs']==b['pairs']==g['pairs']
 for k,v in [('bruteTests',b['tests']),('gridTests',g['tests']),('candidates',g['candidates']),('rawPairs',g['raw']),('insertions',g['insertions']),('cells',g['buckets']),('matches',len(b['pairs'])),('missing',0),('extra',0)]:assert r[k]==v
csvrows=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(csvrows)==108
for a,b in zip(csvrows,rows):
 assert all((json.loads(a[k])==v if isinstance(v,list) else float(a[k])==v) for k,v in b.items())
r=random.Random(12);extra=[([],10),([dict(x1=0,y1=0,x2=10,y2=10),dict(x1=10,y1=10,x2=20,y2=20),dict(x1=10,y1=10,x2=10,y2=10)],10)]
for n in [1,10,100]:
 for size in [.5,7,30]:
  a=[]
  for _ in range(n):
   x,y=r.randrange(-100,100),r.randrange(-100,100);a.append(dict(x1=x,y1=y,x2=x+r.randrange(30),y2=y+r.randrange(30)))
  extra.append((a,size))
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([a,s])=>[m.grid(a,s),m.brute(a)])))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps(extra).encode()))
for (a,s),(g,b) in zip(extra,out):assert (g,b)==ref(a,s)
print('108 archived +11 extra zero/negative/touch/point/noninteger-cell configurations, independent vector closed intersections and grid-range overlap counts, all lists/metrics exact')
print('brute',sum(r['bruteTests'] for r in rows),'grid',sum(r['gridTests'] for r in rows),'equal counts',sum(r['bruteTests']==r['gridTests'] for r in rows))
