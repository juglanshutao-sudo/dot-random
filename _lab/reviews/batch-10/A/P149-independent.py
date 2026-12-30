import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>{let p=m.generate(...l);return {p,s:m.solve(p)}})))"
rows=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
for row in rows:
 data=row['p'];n=data['n'];v=data['nums'];opts=[]
 for y in range(n):
  a=[]
  for m in range(1<<n):
   if m&(m<<1):continue
   keep=[v[y*n+x] for x in range(n) if not m>>x&1]
   if len(keep)==len(set(keep)):a.append(m)
  opts.append(a)
 sols=[];tested=0
 def rec(y,path,cols):
  global tested
  if y==n:
   tested+=1;white={y*n+x for y,m in enumerate(path) for x in range(n) if not m>>x&1}
   seen={next(iter(white))};q=list(seen)
   while q:
    i=q.pop()
    for j in white-seen:
     if abs(i%n-j%n)+abs(i//n-j//n)==1:seen.add(j);q.append(j)
   if seen==white:sols.append([1 if m>>x&1 else 2 for m in path for x in range(n)])
   return
  for m in opts[y]:
   if path and m&path[-1]:continue
   if any(not m>>x&1 and v[y*n+x] in cols[x] for x in range(n)):continue
   nxt=[c|({v[y*n+x]} if not m>>x&1 else set()) for x,c in enumerate(cols)]
   rec(y+1,path+[m],nxt)
 rec(0,[],[set() for _ in range(n)])
 assert sols==row['s'] and len(sols)==1
 print(n,'row options',list(map(len,opts)),'non-adjacent row-col feasible',tested,'unique connected solution black',sols[0].count(1))
