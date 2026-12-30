import sys,json,subprocess
from pathlib import Path
p=Path(sys.argv[1]).resolve()
js="const M=require('./core.js');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let p=M.level(i);return [p,M.solve(p)]})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));out=[]
for P,sol in data:
 n=P['n'];giv=P['givens'];N=n*n;anchors=sorted((v,i) for i,v in enumerate(giv) if v);assert anchors[0][0]==1 and anchors[-1][0]==N
 nbr=[set(j for j in range(N) if abs(i//n-j//n)+abs(i%n-j%n)==1) for i in range(N)]
 reserved={i for v,i in anchors};segments=[]
 for (v,a),(w,b) in zip(anchors,anchors[1:]):
  paths=[]
  def gen(path,used):
   if len(path)==w-v+1:
    if path[-1]==b:paths.append(path)
    return
   for j in nbr[path[-1]]-used:
    if j in reserved and j!=b:continue
    if j==b and len(path)!=w-v:continue
    gen(path+[j],used|{j})
  gen([a],{a});assert paths
  segments.append((v,paths))
 ans=[]
 def cover(rest,occupied,seq):
  if not rest:
   a=[0]*N
   for v,path in seq:
    for i,x in enumerate(path):a[x]=v+i
   ans.append(a);return
  viable=[(v,[path for path in paths if not set(path[1:-1])&occupied]) for v,paths in rest];v,paths=min(viable,key=lambda x:len(x[1]))
  for path in paths:cover([(u,p) for u,p in rest if u!=v],occupied|set(path[1:-1]),seq+[(v,path)])
 cover(segments,set(),[])
 assert len(ans)==1 and ans==sol
 out.append(dict(n=n,givens=giv,solution=ans[0]));print(n,'unique independent anchored gap paths/disjoint exact cover',sum(len(paths) for _,paths in segments))
print(json.dumps(out))
