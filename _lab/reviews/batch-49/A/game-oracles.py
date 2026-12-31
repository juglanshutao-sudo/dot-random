import itertools
def nawabari(R,C,clues):
 """Independent exact cover of cells by valid rectangles. clues coordinate->count."""
 candidates=[]
 for top in range(R):
  for bottom in range(top,R):
   for left in range(C):
    for right in range(left,C):
     cells={(r,c) for r in range(top,bottom+1) for c in range(left,right+1)}
     inside=[(r,c,v) for (r,c),v in clues.items() if (r,c) in cells]
     if len(inside)!=1:continue
     r,c,v=inside[0]
     if (r==top)+(r==bottom)+(c==left)+(c==right)!=v:continue
     mask=sum(1<<(r*C+c) for r,c in cells)
     candidates.append((mask,(top,bottom,left,right)))
 full=(1<<(R*C))-1;solutions=[]
 def walk(used,rects):
  if used==full:solutions.append(rects);return
  i=((~used)&full)&-((~used)&full)
  for m,r in candidates:
   if m&i and not m&used:walk(used|m,rects+[r])
 walk(0,[])
 return solutions
def quixo_lines(board,n=5):
 lines=[[(r,c) for c in range(n)] for r in range(n)]+[[(r,c) for r in range(n)] for c in range(n)]+[[(i,i) for i in range(n)],[(i,n-1-i) for i in range(n)]]
 return {board[l[0][0]*n+l[0][1]] for l in lines if board[l[0][0]*n+l[0][1]] and len({board[r*n+c] for r,c in l})==1}
def quixo_moves(board,n,turn):
 out=[]
 for i,v in enumerate(board):
  r,c=divmod(i,n)
  if (r not in (0,n-1) and c not in (0,n-1)) or v not in (0,turn):continue
  for j in [r*n,r*n+n-1,c,(n-1)*n+c]:
   if j!=i:out.append((i,j))
 return sorted(set(out))
def quixo_apply(board,n,turn,i,j):
 assert (i,j) in quixo_moves(board,n,turn)
 r,c=divmod(i,n);rr,cc=divmod(j,n);dr=(r>rr)-(r<rr);dc=(c>cc)-(c<cc)
 path=[(rr+k*dr)*n+cc+k*dc for k in range(abs(r-rr)+abs(c-cc)+1)]
 b=board.copy()
 for a,z in zip(path,path[1:]):b[z]=board[a]
 b[j]=turn
 return b
