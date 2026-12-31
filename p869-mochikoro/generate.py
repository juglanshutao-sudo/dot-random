import random,json
rng=random.Random(869);levels=[]
w=h=4;n=16
orth=[{j for j in range(n) if abs(i%w-j%w)+abs(i//w-j//w)==1} for i in range(n)]
diag=[{j for j in range(n) if max(abs(i%w-j%w),abs(i//w-j//w))==1} for i in range(n)]
sq=[{i,i+1,i+w,i+w+1} for i in range(n) if i%w<w-1 and i//w<h-1]
def comps(S,N):
 S=set(S);out=[]
 while S:
  p=S.pop();g={p};q=[p]
  while q:
   a=q.pop()
   for j in S&N[a]:S.remove(j);g.add(j);q.append(j)
  out.append(g)
 return out
patterns=[]
for m in range(1,1<<n):
 W={i for i in range(n) if m>>i&1}
 if any(not q&W for q in sq) or len(comps(W,diag))!=1:continue
 G=comps(W,orth)
 if any(len(g)!=(max(i%w for i in g)-min(i%w for i in g)+1)*(max(i//w for i in g)-min(i//w for i in g)+1) for g in G):continue
 patterns.append((W,G))
def fit(c,g):
 return set(c)<=set().union(*g) and all(len(set(c)&t)<=1 and all(c[i]==len(t) for i in set(c)&t) for t in g)
rng.shuffle(patterns)
for W,G in patterns:
 if not 2<=len(G)<=6:continue
 c={rng.choice(sorted(g)):len(g) for g in G}
 if sum(fit(c,g) for _,g in patterns)!=1:continue
 for i in list(c):
  v=c.pop(i)
  if sum(fit(c,g) for _,g in patterns)!=1:c[i]=v
 if len(c)<2:continue
 levels.append(dict(w=w,h=h,clues=c,solution=[0 if i in W else 1 for i in range(n)]))
 if len(levels)==4:break
assert len(levels)==4
json.dump(levels,open('levels.json','w'));print('independent masks',len(patterns),'unique clues',[l['clues'] for l in levels])
