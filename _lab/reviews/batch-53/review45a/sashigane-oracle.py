from itertools import combinations
def solve(l,limit=3):
 n=l['n']; clues={int(k):v for k,v in l['clues'].items()}
 by=[[] for _ in range(n*n)]
 for row in range(n):
  for col in range(n):
   for x in range(n):
    for y in range(n):
     if x==col or y==row:continue
     b,h,v=row*n+col,row*n+x,y*n+col
     cells={row*n+j for j in range(min(col,x),max(col,x)+1)}|{j*n+col for j in range(min(row,y),max(row,y)+1)}
     good=True
     for c in cells&clues.keys():
      m=clues[c]
      if c==b:good&=(m=='○' or m==str(len(cells)))
      elif c==h:good&=(m==('→' if x<col else '←'))
      elif c==v:good&=(m==('↓' if y<row else '↑'))
      else:good=False
     if good:
      item=(sum(1<<c for c in cells),(b,h,v))
      for c in cells:by[c].append(item)
 sols=[]
 def search(rem,parts):
  if len(sols)>=limit:return
  if rem==0:sols.append(tuple(parts));return
  opts=None
  for c in range(n*n):
   if rem>>c&1:
    cc=[item for item in by[c] if rem&item[0]==item[0]]
    if opts is None or len(cc)<len(opts):opts=cc
    if not opts:return
  for m,t in opts:search(rem^m,parts+[t])
 search((1<<(n*n))-1,[])
 return sols
