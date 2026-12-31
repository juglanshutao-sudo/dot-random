import random,json,itertools
N=4
rects=[]
for r in range(N):
 for c in range(N):
  for R in range(r,N):
   for C in range(c,N):
    cells={x*N+y for x in range(r,R+1) for y in range(c,C+1)}
    rects.append(([r,c,R,C],cells))
def border(rect,i):
 r,c,R,C=rect;y,x=divmod(i,N)
 return (y==r)+(y==R)+(x==c)+(x==C)
def solutions(clues):
 ids=set(i for i,_ in clues)
 opts=[[(rect,cells) for rect,cells in rects if i in cells and len(cells&ids)==1 and border(rect,i)==v] for i,v in clues]
 ans=[]
 def go(k,used,path):
  if len(ans)>1:return
  if k==len(opts):
   if len(used)==16:ans.append(path)
   return
  for rect,cells in opts[k]:
   if not cells&used:go(k+1,used|cells,path+[rect])
 go(0,set(),[])
 return ans
rng=random.Random(773);levels=[]
for _ in range(5000):
 regions=[[0,0,3,3]]
 for cut in range(rng.randrange(3,6)):
  choices=[(j,axis,k) for j,(r,c,R,C) in enumerate(regions) for axis,a,b in [(0,r,R),(1,c,C)] for k in range(a,b)]
  if not choices:break
  j,axis,k=rng.choice(choices);r,c,R,C=regions.pop(j)
  regions += [[r,c,k,C],[k+1,c,R,C]] if axis==0 else [[r,c,R,k],[r,k+1,R,C]]
 clues=[]
 for rect in regions:
  r,c,R,C=rect;i=rng.randrange(r,R+1)*4+rng.randrange(c,C+1);clues.append((i,border(rect,i)))
 rng.shuffle(clues);ans=solutions(clues)
 if len(ans)==1 and all(sorted(clues)!=sorted(l['clues']) for l in levels) and any(v<2 for i,v in clues):
  levels.append(dict(clues=clues,solution=ans[0]))
  if len(levels)==4:break
assert len(levels)==4
json.dump(levels,open('levels.json','w'),separators=(',',':'));print('4 original unique; 100 possible rectangles, exact cover by clue order')
