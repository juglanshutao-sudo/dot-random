import itertools
def connected_components(cells):
 unseen=set(cells);res=[]
 while unseen:
  todo=[unseen.pop()];part=set(todo)
  while todo:
   r,c=todo.pop()
   for p in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:
    if p in unseen:unseen.remove(p);part.add(p);todo.append(p)
  res.append(part)
 return res
def tasquare(N,dark,clues):
 cells=set(itertools.product(range(N),repeat=2));dark=set(dark);white=cells-dark
 if not dark or not white or dark&set(clues):return False
 if len(connected_components(white))!=1:return False
 comps=connected_components(dark)
 for comp in comps:
  rr,cc=zip(*comp);a,b=max(rr)-min(rr)+1,max(cc)-min(cc)+1
  if a!=b or len(comp)!=a*b:return False
 for (r,c),v in clues.items():
  neighbors={(r+1,c),(r-1,c),(r,c+1),(r,c-1)};counts=[len(part) for part in comps if part&neighbors]
  if v=='?' or v is None:
   if not counts:return False
  elif sum(counts)!=v:return False
 return True
DIRS=[(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]
def abalone_step(board,selected,d,turn):
 S=set(selected)
 if not 1<=len(S)<=3 or any(board.get(c)!=turn for c in S):return None
 add=lambda a,b:(a[0]+b[0],a[1]+b[1])
 opp=3-turn
 # valid selection: contiguous collinear axial positions along one of 3 axes
 aligned=[]
 for axis in DIRS:
  for p in S:
   if {add(p,(j*axis[0],j*axis[1])) for j in range(len(S))}==S:aligned.append(axis)
 if not aligned:return None
 inline=len(S)==1 or d in aligned
 if any(add(p,d) not in board for p in S):return None
 translated={add(p,d) for p in S}
 A=[]
 if inline:
  fronts=translated-S
  if len(fronts)!=1:return None
  z=next(iter(fronts))
  while z in board and board[z]==opp:A.append(z);z=add(z,d)
  if A:
   if len(A)>=len(S) or (z in board and board[z]!=0):return None
  elif board[z]!=0:return None
 else:
  if any(board[z]!=0 for z in translated-S):return None
 out=board.copy()
 for p in S.union(A):out[p]=0
 captured=0
 for p in A:
  z=add(p,d)
  if z in out:out[z]=opp
  else:captured+=1
 for z in translated:out[z]=turn
 return out,captured
