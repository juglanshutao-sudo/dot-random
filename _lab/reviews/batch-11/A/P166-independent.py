import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>{let p=m.generate(...l);return {p,s:m.solve(p)}})))"
rows=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
for row in rows:
 v=row['p'];n=v['n'];cl=v['clues'];options=[]
 for a in itertools.product([1,2],repeat=n):
  top=[0]*(n+1);bottom=[0]*(n+1)
  for x,k in enumerate(a):
   top[x+(k==2)]+=1;bottom[x+(k==1)]+=1
  options.append((a,top,bottom))
 sols=[];tested=0
 def rec(y,pre,path):
  global tested
  if y==n:
   if any(cl[y*(n+1)+x] is not None and cl[y*(n+1)+x]!=pre[x] for x in range(n+1)):return
   tested+=1;graph=[set() for _ in range((n+1)**2)]
   for y,a in enumerate(path):
    for x,k in enumerate(a):
     u=y*(n+1)+x+(k==2);v=(y+1)*(n+1)+x+(k==1);graph[u].add(v);graph[v].add(u)
   seen=set();components=0
   for i in range(len(graph)):
    if i in seen:continue
    components+=1;seen.add(i);q=[i]
    while q:
     j=q.pop()
     for k in graph[j]-seen:seen.add(k);q.append(k)
   if n*n==len(graph)-components:sols.append([v for a in path for v in a])
   return
  for a,top,bottom in options:
   if all(cl[y*(n+1)+x] is None or cl[y*(n+1)+x]==top[x]+pre[x] for x in range(n+1)):rec(y+1,bottom,path+[a])
 rec(0,[0]*(n+1),[])
 assert sols==row['s'] and len(sols)==1
 print(n,'clues',sum(x is not None for x in cl),'degree-feasible',tested,'unique forest')
