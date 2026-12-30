import random,json,collections
n=4;N=n*n;rng=random.Random(469)
adj=[[j for j in range(N) if abs(i//n-j//n)+abs(i%n-j%n)==1] for i in range(N)]
boundary={i for i in range(N) if i//n in [0,n-1] or i%n in [0,n-1]}
def flood(S,start):
  seen=set(start)&S;q=list(seen)
  for i in q:
    for j in adj[i]:
      if j in S and j not in seen:seen.add(j);q.append(j)
  return seen
def signature(white,clues):
 def sight(i):
  x,y=i%n,i//n;count=1
  for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
   a,b=x+dx,y+dy
   while 0<=a<n and 0<=b<n and b*n+a in white:
    count+=1;a+=dx;b+=dy
  return count
 return tuple(sight(i) for i in clues)
# Generate by enumerating each possible nonclue assignment for chosen clues.
out=[];seen=set()
for attempt in range(100):
 c=tuple(sorted(rng.sample(range(N),5)))
 if c in seen:continue
 seen.add(c);free=[i for i in range(N) if i not in c];bucket={}
 for mask in range(1<<len(free)):
  black={k for i,k in enumerate(free) if mask>>i&1};white=set(range(N))-black
  if flood(white,{min(white)})!=white or flood(black,boundary)!=black:continue
  sig=signature(white,c);bucket.setdefault(sig,[]).append(black)
 cand=[(s,v[0]) for s,v in bucket.items() if len(v)==1 and 4<=len(v[0])<=8 and len(set(s))>=3]
 if not cand:continue
 sig,b=rng.choice(cand);out.append(dict(n=n,clues=dict(zip(c,sig)),solution=[int(i in b) for i in range(N)]));print('clue positions',c,'signature',sig,'unique among',2**len(free),'assignments')
 if len(out)==4:break
assert len(out)==4
open('puzzles.json','w').write(json.dumps(out,indent=2)+'\n')
