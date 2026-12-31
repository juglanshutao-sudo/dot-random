from collections import deque
def line_lengths(board,cell,directions):
 v=board[cell]
 out=[]
 for dx,dy in directions:
  n=1
  for sign in (-1,1):
   q=(cell[0]+sign*dx,cell[1]+sign*dy)
   while board.get(q,0)==v:
    n+=1;q=(q[0]+sign*dx,q[1]+sign*dy)
  out.append(n)
 return out
def yavalath_terminal(board,cell):
 lengths=line_lengths(board,cell,[(1,0),(0,1),(1,-1)])
 if max(lengths)>=4:return board[cell]
 if 3 in lengths:return 3-board[cell]
 return 0
def sukoro(n,entries,clues):
 # entries maps cells to assigned values, missing means empty.
 active=set(entries)
 if not active:return False
 if any(entries.get(c,0)!=v for c,v in clues.items()):return False
 neigh=lambda c:[(c[0]+dy,c[1]+dx) for dy,dx in ((0,1),(1,0),(-1,0),(0,-1)) if (c[0]+dy,c[1]+dx) in active]
 for c,v in entries.items():
  ns=neigh(c)
  if len(ns)!=v or not 1<=v<=4 or any(entries[q]==v for q in ns):return False
 seen={next(iter(active))};todo=list(seen)
 while todo:
  for q in neigh(todo.pop()):
   if q not in seen:seen.add(q);todo.append(q)
 return seen==active
