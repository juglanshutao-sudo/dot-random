import random,json
rng=random.Random(517);W=4;H=4;N=W*H
def rects(i):
 x,y=i%W,i//W
 for h in range(1,H-y+1):
  for w in range(1,W-x+1):yield [j*W+k for j in range(y,y+h)for k in range(x,x+w)],w,h
def corner(b):
 return all(-1 in arr or len(set(arr))<4 for i in range(N) if i%W<W-1 and i//W<H-1 for arr in [[b[i],b[i+1],b[i+W],b[i+W+1]]])
def layout():
 b=[-1]*N;r=[]
 def fill():
  if -1 not in b:return 4<=len(r)<=7 and {('+' if w==h else '-' if w>h else '|')for c,w,h in r}=={'+','-','|'}
  i=b.index(-1);opts=list(rects(i));rng.shuffle(opts)
  if len(r)>6:return False
  for c,w,h in opts:
   if any(b[j]>=0 for j in c):continue
   k=len(r)
   for j in c:b[j]=k
   r.append((c,w,h))
   if corner(b) and fill():return True
   r.pop()
   for j in c:b[j]=-1
  return False
 if fill():return r
def solve(clues):
 b=[-1]*N;out=[]
 def rec():
  if len(out)>1:return
  if -1 not in b:out.append(b[:]);return
  i=b.index(-1)
  for c,w,h in rects(i):
   if any(b[j]>=0 for j in c):continue
   q=[j for j in c if j in clues]
   if len(q)!=1 or clues[q[0]]!=('+' if w==h else '-' if w>h else '|'):continue
   for j in c:b[j]=q[0]
   if corner(b):rec()
   for j in c:b[j]=-1
 rec();return out
out=[];seen=set()
for k in range(200):
 r=layout()
 if not r:continue
 clue={rng.choice(c):('+' if w==h else '-' if w>h else '|')for c,w,h in r}
 key=tuple(sorted(clue.items()))
 if key in seen:continue
 seen.add(key);s=solve(clue)
 if len(s)==1:
  out.append(dict(w=W,h=H,clues=clue,solution=s[0]));print('generated',k,'clues',sorted(clue.items()),'unique exact cover',s[0])
  if len(out)==4:break
assert len(out)==4
open('puzzles.json','w').write(json.dumps(out,indent=2)+'\n')
