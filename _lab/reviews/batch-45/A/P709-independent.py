import json,sys,subprocess,hashlib,itertools
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
data=json.loads((p/'levels.json').read_text())
cells=set(itertools.product(range(4),repeat=2)); idx=lambda rc:rc[0]*4+rc[1]
pairs=[(a,b) for a in cells for b in cells if abs(a[0]-b[0])+abs(a[1]-b[1])==1]
valid=[]
for n in range(1<<16):
 dark={c for c in cells if (n>>idx(c))&1}; white=cells-dark
 if not white or any(a in dark and b in dark for a,b in pairs):continue
 seen={next(iter(white))}
 while True:
  nxt=seen|{b for a,b in pairs if a in seen and b in white}
  if nxt==seen:break
  seen=nxt
 if seen==white:valid.append(dark)
for l in data:
 sols=[]
 for D in valid:
  good=True
  for i,d,val in l['clues']:
   r,c=divmod(i,4)
   if (r,c) in D:continue
   pred=[lambda a,b:b==c and a<r,lambda a,b:a==r and b>c,lambda a,b:b==c and a>r,lambda a,b:a==r and b<c][d]
   if sum(pred(a,b) for a,b in D)!=val:good=False;break
  if good:sols.append(sorted(map(idx,D)))
 assert sols==[sorted(l['solution'])],sols
print(len(valid),'connected independent dark sets from 65536 masks;',len(data),'unique puzzles with independent geometric rays')
