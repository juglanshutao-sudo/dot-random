import itertools,random,json
rng=random.Random(501);out=[];seen=set()
# Each atomic white triangle has integer-coordinate vertices on doubled cell grid, area 1.
def geom(w,h):
 v=[];adj=[]
 for i in range(w*h):
  x=2*(i%w);y=2*(i//w);p=[(x,y),(x+2,y),(x+2,y+2),(x,y+2)];c=(x+1,y+1)
  for k in range(4):
   v.append([p[k],p[(k+1)%4],c]);nb=[i*4+(k+1)%4,i*4+(k+3)%4]
   dx,dy=[(0,-1),(1,0),(0,1),(-1,0)][k];a=i%w+dx;b=i//w+dy
   if 0<=a<w and 0<=b<h:nb.append((b*w+a)*4+(k+2)%4)
   adj.append(nb)
 return v,adj
def valid(b,v,adj):
 white=set()
 for i,s in enumerate(b):
  if s==0:white.update(range(i*4,i*4+4))
  elif s>0:white.update([i*4+(s+1)%4,i*4+(s+2)%4])
 while white:
  start=white.pop();q=[start]
  for u in q:
   for j in adj[u]:
    if j in white:white.remove(j);q.append(j)
  pts=[p for u in q for p in v[u]]
  x=[p[0] for p in pts];y=[p[1] for p in pts];u=[a+b for a,b in pts];z=[a-b for a,b in pts]
  if (max(x)-min(x))*(max(y)-min(y))!=len(q) and (max(u)-min(u))*(max(z)-min(z))!=2*len(q):return False
 return True
for w,h,black_count in [(3,3,3),(3,3,2),(4,3,6),(4,3,5)]:
 v,adj=geom(w,h);N=w*h
 for attempt in range(80):
  c=tuple(sorted(rng.sample(range(N),black_count)))
  if (w,h,c) in seen:continue
  seen.add((w,h,c));free=[i for i in range(N) if i not in c];neigh=[[j for j in free if abs(j%w-i%w)+abs(j//w-i//w)==1] for i in c];bucket={}
  for arr in itertools.product(range(5),repeat=len(free)):
   if not any(arr):continue
   b=[-1]*N
   for i,s in zip(free,arr):b[i]=s
   if valid(b,v,adj):
    sig=tuple(sum(b[j]>0 for j in a)for a in neigh);bucket.setdefault(sig,[]).append(b)
  # Include all-white solution where applicable before declaring uniqueness
  b=[-1 if i in c else 0 for i in range(N)]
  if valid(b,v,adj):bucket.setdefault((0,)*len(c),[]).append(b)
  cand=[(sig,b[0])for sig,b in bucket.items()if len(b)==1 and sum(x>0 for x in b[0])>=2]
  if cand:
   sig,b=rng.choice(cand);out.append(dict(w=w,h=h,clues=dict(zip(c,sig)),solution=b));print('shape',w,h,c,'clues',sig,'candidate assignments',5**len(free),'unique')
   if len(out)==4:break
 if len(out)==4:break
assert len(out)==4
open('puzzles.json','w').write(json.dumps(out,indent=2)+'\n')
