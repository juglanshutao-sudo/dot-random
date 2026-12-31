import itertools
def connected(cells):
 if not cells:return False
 seen={next(iter(cells))};todo=list(seen)
 while todo:
  r,c=todo.pop()
  for v in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:
   if v in cells and v not in seen:seen.add(v);todo.append(v)
 return seen==cells
def galaxies(R,C,centers):
 # Doubled coordinates of centers and row/column edges. Cell centers at odd coordinates.
 cells=list(itertools.product(range(R),range(C)));by={c:i for i,c in enumerate(cells)}
 required=[{(r,c) for r,c in cells if abs(2*r+1-y)<=1 and abs(2*c+1-x)<=1} for y,x in centers]
 N=R*C;opts=[]
 for j,(y,x) in enumerate(centers):
  options=[]
  for mask in range(1,1<<N):
   S={cells[i] for i in range(N) if mask>>i&1}
   if not required[j]<=S or any(required[k]&S for k in range(len(centers)) if k!=j):continue
   rot={(y-r-1,x-c-1) for r,c in S}
   if rot==S and connected(S):options.append(mask)
  opts.append(options)
 order=sorted(range(len(centers)),key=lambda j:len(opts[j]));full=(1<<N)-1;sol=[]
 def go(i,used,parts):
  if i==len(order):
   if used==full:sol.append(parts.copy())
   return
  j=order[i]
  for mask in opts[j]:
   if not mask&used:parts[j]=mask;go(i+1,used|mask,parts);del parts[j]
 go(0,0,{})
 return sol
