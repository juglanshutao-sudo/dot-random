import sys,hashlib,json,itertools,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
D=json.loads((p/'levels.json').read_text());C=list(itertools.product(range(4),repeat=2));dirs=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]
for l in D:
 clues={divmod(i,4):dirs[d] for i,d in l['clues']};valid=[]
 for c in itertools.combinations(C,5):
  if any(x in clues for x in c):continue
  if [sum(x==i for x,y in c) for i in range(4)]!=l['rows'] or [sum(y==i for x,y in c) for i in range(4)]!=l['cols']:continue
  if not all(any((a-y)*dx==(b-x)*dy and (a-y)*dy+(b-x)*dx>0 for a,b in c) for (y,x),(dy,dx) in clues.items()):continue
  valid.append(sorted(y*4+x for y,x in c))
 assert valid==[l['solution']],valid
print(len(D),'unique solutions after independent row/column and positive parallel ray cross/dot oracle over',len(D)*4368,'5-bead combinations')
