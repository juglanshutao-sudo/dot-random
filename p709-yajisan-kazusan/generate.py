import random,json,itertools
N=4
def ray(i,d):
 r,c=divmod(i,N);dr,dc=[(-1,0),(0,1),(1,0),(0,-1)][d];a=[]
 while 0<=r+dr<N and 0<=c+dc<N:
  r+=dr;c+=dc;a.append(r*N+c)
 return set(a)
def ok(s):
 for i in s:
  if any(j in s for j in [i-N,i+N] if 0<=j<16) or any(j in s for j in [i-1,i+1] if 0<=j<16 and i//N==j//N):return False
 white=set(range(16))-s;seen={min(white)}
 while True:
  more=seen|{j for i in seen for j in white if abs(i//N-j//N)+abs(i%N-j%N)==1}
  if more==seen:return seen==white
  seen=more
valid=[{i for i in range(16) if m>>i&1} for m in range(65536)];valid=[s for s in valid if ok(s)]
rng=random.Random(709);levels=[];pool=[s for s in valid if len(s)>=4]
for trial in range(10000):
 s=rng.choice(pool);choices=[]
 for i in range(16):
  for d in range(4):
   rr=ray(i,d)
   if not rr:continue
   v=len(s&rr)
   if i in s:v=(v+1)%(len(rr)+1)
   choices.append((i,d,v))
 rem=valid[:];cl=[]
 while len(rem)>1:
  candidates=[(sum(i in u or len(u&ray(i,d))==v for u in rem),(i,d,v)) for i,d,v in choices if all(i!=x[0] for x in cl)]
  if not candidates:break
  best=min(n for n,_ in candidates)
  if best==len(rem):break
  c=rng.choice([c for n,c in candidates if n==best]);cl.append(c);i,d,v=c
  rem=[u for u in rem if i in u or len(u&ray(i,d))==v]
 if len(rem)==1 and any(i in s for i,d,v in cl) and len(cl)>=4:
  levels.append(dict(clues=cl,solution=sorted(s)))
  if len(levels)==4:break
assert len(levels)==4
json.dump(levels,open('levels.json','w'),separators=(',',':'))
print('valid masks',len(valid), 'levels',len(levels))
