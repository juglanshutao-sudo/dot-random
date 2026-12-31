import itertools
def conn4(board,R,C,side):
 for r,c in itertools.product(range(R),range(C)):
  for dr,dc in [(0,1),(1,0),(1,1),(1,-1)]:
   coords=[(r+i*dr,c+i*dc) for i in range(4)]
   if all(0<=a<R and 0<=b<C and board[a*C+b]==side for a,b in coords):return True
 return False
def shinro(occ,R,C,row,col,arrows):
 # arrows triples cell, direction row/column, stores nonoccupiable hint
 if set(occ)&{x for x,_,_ in arrows}:return False
 if [sum((r,c) in occ for c in range(C)) for r in range(R)]!=row:return False
 if [sum((r,c) in occ for r in range(R)) for c in range(C)]!=col:return False
 for (r,c),dy,dx in arrows:
  y,x=r+dy,c+dx;found=False
  while 0<=y<R and 0<=x<C:
   if (y,x) in occ:found=True;break
   y+=dy;x+=dx
  if not found:return False
 return True
def c4_drop(board,R,C,side,column):
 for r in range(R-1,-1,-1):
  i=r*C+column
  if board[i]==0:
   b=board.copy();b[i]=side;return b,i
 return None
