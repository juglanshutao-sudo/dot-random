import random,json
N=4
def nbr(i):
 return {j for j in range(16) if abs(i//N-j//N)+abs(i%N-j%N)==1}
def ok(s):
 if not s:return False
 if any({i,i+1,i+4,i+5}<=s for i in range(16) if i%4<3 and i//4<3):return False
 seen={min(s)}
 while True:
  more=seen|set.union(*(nbr(i) for i in seen))&s
  if more==seen:return seen==s
  seen=more
def count(i,s):
 y,x=divmod(i,N);tot=0
 for dy,dx in [(0,1),(0,-1),(1,0),(-1,0)]:
  r,c=y+dy,x+dx
  while 0<=r<N and 0<=c<N and r*N+c in s:
   tot+=1;r+=dy;c+=dx
 return tot
valid=[]
for m in range(65536):
 s={i for i in range(16) if m>>i&1}
 if ok(s):valid.append(s)
rng=random.Random(725);pool=[s for s in valid if 5<=len(s)<=9];levels=[]
for _ in range(10000):
 s=rng.choice(pool)
 if any(sorted(s)==l['solution'] for l in levels):continue
 rem=valid[:];cl=[];choices=[(i,count(i,s)) for i in range(16) if i not in s]
 while len(rem)>1:
  candidates=[(sum(i not in u and v==count(i,u) for u in rem),(i,v)) for i,v in choices if (i,v) not in cl]
  if not candidates:break
  best=min(n for n,_ in candidates)
  if best==len(rem):break
  i,v=rng.choice([c for n,c in candidates if n==best]);cl.append((i,v));rem=[u for u in rem if i not in u and count(i,u)==v]
 if len(rem)==1 and len(cl)>=3 and any(v>=3 for i,v in cl):
  levels.append(dict(clues=cl,solution=sorted(s)))
  if len(levels)==4:break
assert len(levels)==4
json.dump(levels,open('levels.json','w'),separators=(',',':'));print(len(valid),'connected no-2×2 sets; 4 unique')
