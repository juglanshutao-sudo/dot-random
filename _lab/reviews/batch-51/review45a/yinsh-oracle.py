DIRS=[(1,0),(0,1),(1,-1),(-1,0),(0,-1),(-1,1)]
def destinations(board,origin):
 # Board coordinates map to {'ring'/ 'marker' owner} tuples.
 out={}
 for d in DIRS:
  q=(origin[0]+d[0],origin[1]+d[1]);passed=[];seen_marker=False
  while q in board:
   k=board[q]
   if k and k[0]=='ring':break
   if k and k[0]=='marker':seen_marker=True;passed.append(q)
   else:
    out[q]=tuple(passed)
    if seen_marker:break
   q=(q[0]+d[0],q[1]+d[1])
 return out
def five_rows(board,side):
 target=('marker',side);out=set()
 for d in DIRS[:3]:
  for p in board:
   row=tuple((p[0]+i*d[0],p[1]+i*d[1]) for i in range(5))
   if all(board.get(q)==target for q in row):out.add(frozenset(row))
 return out
