import random,json
rng=random.Random(837)
def options(n):
 out=[]
 for r in range(n):
  for c in range(n):
   for x in range(n):
    for y in range(n):
     if x==c or y==r:continue
     cells=set((r,i) for i in range(min(x,c),max(x,c)+1))|set((j,c) for j in range(min(y,r),max(y,r)+1))
     marks={(r,c):str(len(cells)),(r,x):'←' if x>c else '→',(y,c):'↑' if y>r else '↓'}
     out.append((cells,marks,[(r,c),(r,x),(y,c)]))
 return out
def solve(n,clues,limit=2):
 opts=[q for q in options(n) if all(i not in clues or clues[i]==q[1].get(i) or (clues[i]=='○' and i==q[2][0]) for i in q[0])]
 out=[]
 def visit(rem,gs):
  if len(out)>=limit:return
  if not rem:out.append(gs);return
  cand=[q for q in opts if q[0]<=rem]
  i=min(rem,key=lambda p:sum(p in q[0] for q in cand))
  matches=[q for q in cand if i in q[0]];rng.shuffle(matches)
  for q in matches:visit(rem-q[0],gs+[q])
 visit(set((r,c) for r in range(n) for c in range(n)),[]);return out
levels=[]
for n in [4,5,5,6]:
 sol=solve(n,{},1)[0];clues={p:v for q in sol for p,v in q[1].items()}
 for p,m in list(clues.items()):
  if m.isdigit() and rng.random()<.5:clues[p]='○'
 keys=list(clues);rng.shuffle(keys)
 for k in keys:
  if len(clues)<4:break
  v=clues.pop(k)
  if len(solve(n,clues))!=1:clues[k]=v
 # retain cue variety by restoring if necessary
 for q in sol:
  for k,v in q[1].items():
   if v.isdigit() and not any(x.isdigit() for x in clues.values()):clues[k]=v
   elif not v.isdigit() and not any(x in '←→↑↓' for x in clues.values()):clues[k]=v
 assert len(solve(n,clues))==1
 levels.append({'n':n,'clues':{str(r*n+c):v for (r,c),v in clues.items()},'solution':[[r*n+c for r,c in q[2]] for q in sol]})
json.dump(levels,open('levels.json','w'),ensure_ascii=False);print([(l['n'],len(l['clues']),len(l['solution'])) for l in levels])
