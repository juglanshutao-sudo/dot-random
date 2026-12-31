import itertools,collections,json,random
rng=random.Random(853)
def groups(w,h):
 n=w*h;neigh=[set(j for j in range(n) if abs(i%w-j%w)+abs(i//w-j//w)==1) for i in range(n)]
 sq=[{i,i+1,i+w,i+w+1} for i in range(n) if i%w<w-1 and i//w<h-1];D=collections.defaultdict(list)
 for m in range(1,1<<n):
  white={i for i in range(n) if (m>>i)&1}
  if any(q<=white or not q&white for q in sq):continue
  deg={i:neigh[i]&white for i in white}
  if any(not z for z in deg.values()):continue
  ends=sorted(i for i,z in deg.items() if len(z)==1)
  if len(ends)<2:continue
  seen={next(iter(white))};todo=list(seen)
  while todo:
   for j in deg[todo.pop()]-seen:seen.add(j);todo.append(j)
  if seen!=white:continue
  clues=[]
  for i in ends:
   j=next(iter(deg[i]));d=j-i;k=2
   while j+d in neigh[j]&white:k+=1;j+=d
   clues.append((i,k))
  D[tuple(clues)].append([0 if i in white else 1 for i in range(n)])
 return D
levels=[]
for w,h in [(4,4),(4,5)]:
 D=groups(w,h);entries=[(q,v[0]) for q,v in D.items() if len(v)==1 and len(q)>=2 and len(q)<=5]
 rng.shuffle(entries);picked=0
 for q,v in entries:
  clues=dict(q)
  # remove a number while retaining endpoint, only when unique across every pattern
  for i in list(clues):
   options=[v for t,vs in D.items() if set(dict(t))==set(clues) and all(j==i or not k or dict(t)[j]==k for j,k in clues.items()) for v in vs]
   if len(options)==1:clues[i]=0;break
  if all(k==0 for k in clues.values()):continue
  levels.append(dict(w=w,h=h,clues=clues,solution=v));picked+=1
  if picked==2:break
assert len(levels)==4
json.dump(levels,open('levels.json','w'));print([(l['w'],l['h'],l['clues']) for l in levels])
