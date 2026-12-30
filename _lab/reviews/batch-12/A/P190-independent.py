import sys,json,subprocess,math,heapq
from pathlib import Path
p=Path(sys.argv[1]).resolve()
def generate(n,seed,type,w):
 def r():
  nonlocal seed;seed=(seed*1664525+1013904223)%2**32;return seed/2**32
 return [[i,j,int(r()*(w+1))] for i in range(n) for j in range(n) if i!=j and r()<(.5 if type=='dense' else .12)]
def distance(n,e,s):
 d=[math.inf]*n;d[s]=0
 for i in range(n-1):
  old=d.copy()
  for a,b,w in e:d[b]=min(d[b],old[a]+w)
  if d==old:break
 return [None if x==math.inf else x for x in d]
def replay(n,e,s,mode):
 d=[math.inf]*n;d[s]=0;out=[];queue=[(0,s)];adj=[[] for _ in range(n)]
 for a,b,w in e:adj[a].append((b,w))
 stats=dict(push=1,pop=0,stale=0,edge=0,relax=0,heapCompare=0,bucketAdvance=0)
 done=set();last=0
 while queue:
  if mode=='heap':v=min(queue);queue.remove(v)
  else:
   target=min(x[0] for x in queue);ix=max(i for i,x in enumerate(queue) if x[0]==target);v=queue.pop(ix);stats['bucketAdvance']+=v[0]-last;last=v[0]
  z,a=v;stats['pop']+=1
  if a in done or z!=d[a]:stats['stale']+=1;continue
  done.add(a);out.append(a)
  for b,w in adj[a]:
   stats['edge']+=1
   if b not in done and z+w<d[b]:
    d[b]=z+w;stats['relax']+=1;stats['push']+=1;queue.append((d[b],b))
 return out,stats
# Replay binary heap compare path with explicit arrays, independently derive from
# sift-up and choose smaller child. No JS code is imported for reference.
def comparison_count(n,e,s):
 h=[];c=0;d=[math.inf]*n;d[s]=0;done=set();adj=[[] for _ in range(n)]
 for a,b,w in e:adj[a].append((b,w))
 def put(x):
  nonlocal c
  h.append(x);i=len(h)-1
  while i:
   j=(i-1)//2;c+=1
   if h[j]<=x:break
   h[i]=h[j];i=j
  h[i]=x
 def get():
  nonlocal c
  v=h[0];last=h.pop();i=0
  if not h:return v
  while 2*i+1<len(h):
   j=2*i+1
   if j+1<len(h):
    c+=1
    if h[j+1]<h[j]:j+=1
   c+=1
   if last<=h[j]:break
   h[i]=h[j];i=j
  h[i]=last;return v
 put((0,s))
 while h:
  z,a=get()
  if a in done or d[a]!=z:continue
  done.add(a)
  for b,w in adj[a]:
   if b not in done and z+w<d[b]:d[b]=z+w;put((d[b],b))
 return c
def verify(n,e,s,h,b):
 truth=distance(n,e,s)
 assert h['dist']==truth==b['dist']
 for mode,r in [('heap',h),('dial',b)]:
  out,stats=replay(n,e,s,mode);stats['heapCompare']=comparison_count(n,e,s) if mode=='heap' else 0
  assert r['finalized']==out and r['stats']==stats,(mode,r['stats'],stats)
  assert r['bucketCount']==((n-1)*max((w for _,_,w in e),default=0)+1 if mode=='dial' else 0)
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==96
for row in archive:
 e=generate(row['n'],row['seed'],row['type'],row['w']);assert e==row['e'];verify(row['n'],e,0,row['heap'],row['dial'])
cases=[[1,[],0],[1,[[0,0,64]],0],[64,[[i,i+1,64] for i in range(63)],0],[64,[[i,i+1,0] for i in range(63)],0],[5,[[0,1,64],[0,2,1],[2,1,1],[1,4,0]],0]]
for seed in [0,1,2,4294967295]:
 for n in [2,64]:
  for w in [0,1,64]:cases.append([n,generate(n,seed,'dense',w),n-1])
js="const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>[m.heap(...a),m.dial(...a)])))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for (n,e,s),(h,b) in zip(cases,out):verify(n,e,s,h,b)
print('96 archived +',len(cases),'boundaries, independent LCG, Bellman-Ford distance, sorted/LIFO queue finalization and all counters exact')
