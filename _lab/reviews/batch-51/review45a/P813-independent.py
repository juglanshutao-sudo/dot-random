import sys,hashlib,json,subprocess,random,itertools
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def build(a):
 n=len(a);T=[[min(a[j:j+(1<<k)]) for j in range(n-(1<<k)+1)] for k in range(n.bit_length())]
 # Construct complete recursive interval catalog by level, with parent references.
 intervals=[(0,n-1,None)];i=0
 while i<len(intervals):
  l,r,par=intervals[i];i+=1
  if l<r:
   mid=(l+r)//2;intervals.extend([(l,mid,(l,r)),(mid+1,r,(l,r))])
 return T,intervals
def query(a,T,intervals,l,r):
 k=(r-l+1).bit_length()-1;w=1<<k
 s=[[l,l+w-1]] if r-l+1==w else [[l,l+w-1],[r-w+1,r]]
 g=sorted([[x,y] for x,y,parent in intervals if l<=x<=y<=r and (parent is None or not(l<=parent[0] and parent[1]<=r))])
 value=min(a[l:r+1])
 assert min(min(a[x:y+1]) for x,y in g)==min(min(a[x:y+1]) for x,y in s)==value
 return dict(value=value,cmp=len(s)-1,cover=s),dict(value=value,cmp=len(g)-1,cover=g)
rng=random.Random(813);cases=[]
for n in list(range(1,19))+[31,32,33,100,127,128]:
 a=[rng.randrange(-15,16) for _ in range(n)];qs=list(itertools.combinations_with_replacement(range(n),2))
 if n>33:qs=rng.sample(qs,300)
 cases.append([a,qs])
for _ in range(25):
 n=rng.randrange(1,129);a=[rng.randrange(-10000,10001) for _ in range(n)];q=[sorted(rng.sample(range(n),2)) if n>1 else [0,0] for _ in range(60)];cases.append([a,q])
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([a,q])=>{let s=m.sparse(a),t=m.segment(a);return [s,t.build,t.cells,q.map(([l,r])=>[m.sparseQuery(s,l,r),m.segQuery(t,l,r)])]})))"
N=0
for i in range(0,len(cases),4):
 cs=cases[i:i+4];out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cs)]))
 for (a,qs),(s,b,c,rows) in zip(cs,out):
  T,intervals=build(a);assert s==dict(levels=T,cells=sum(map(len,T)),build=sum(map(len,T[1:]))) and b==len(a)-1 and c==len(intervals)==2*len(a)-1
  for (l,r),pair in zip(qs,rows):assert pair==list(query(a,T,intervals,l,r));N+=1
print(len(cases),'fresh arrays,',N,'exact values/blocks/segment covers/min-comparison counts checked via direct slice minima and maximal contained independent interval catalog')
logs=[json.loads(x) for x in (p/'evidence/experiment.log').read_text().splitlines() if x.startswith('{')]
for e in logs:
 n,q,mode=e['n'],e['q'],e['mode'];sums=[dict(build=0,query=0,cells=0,total=0) for _ in range(2)];wins=[0,0,0]
 for j in range(1,31):
  seed=(j*2654435761)&0xffffffff
  def rnd(k):
   global seed
   seed=(1664525*seed+1013904223)&0xffffffff;return (seed>>8)%k
  a=[rnd(2001)-1000 for i in range(n)];T,intervals=build(a);cells=[sum(map(len,T)),len(intervals)];b=[cells[0]-n,n-1];cost=[0,0]
  for _ in range(q):
   if mode=='short':l=rnd(n);r=min(n-1,l+rnd(4))
   elif mode=='wide':l=rnd(n//4+1);r=n-1-rnd(n//4+1)
   else:l,r=sorted([rnd(n),rnd(n)])
   for k,v in enumerate(query(a,T,intervals,l,r)):cost[k]+=v['cmp']
  for k in range(2):
   sums[k]['build']+=b[k];sums[k]['cells']+=cells[k];sums[k]['query']+=cost[k];sums[k]['total']+=b[k]+cost[k]
  a1,a2=[b[k]+cost[k] for k in range(2)];wins[0 if a1<a2 else 1 if a1>a2 else 2]+=1
 assert sums==[e['sparse'],e['segment']] and wins==e['fewerTotalSparseSegmentTie']
assert len(logs)==27
print('all 810 archived workloads exact build/cells/query/total counts and comparison distribution independently reproduced')
