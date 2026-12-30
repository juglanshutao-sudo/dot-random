import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]).resolve()
js="const M=require('./core.js');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let p=M.level(i);return [p,M.solve(p)]})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));out=[]
for P,sol in data:
 n=P['n'];cl={c['i']:c['r'] for c in P['clues']};N=n*n;free=set(range(N))-set(cl);allcells=set(range(N));neighbors=[{j for j in allcells if abs(i//n-j//n)+abs(i%n-j%n)==1} for i in allcells]
 # Compute circular runs independently by duplicated 8-bit rotation at first zero.
 def ring(i,black):
  y,x=divmod(i,n);bits=[int((y+dy)*n+x+dx in black and 0<=x+dx<n and 0<=y+dy<n) for dy,dx in [(-1,-1),(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1)]]
  if sum(bits)==8:return [8]
  if sum(bits)==0:return [0]
  k=bits.index(0);s=''.join(map(str,bits[k:]+bits[:k]));return sorted(len(x) for x in s.split('0') if x)
 ans=[];ntried=0
 for k in range(1,len(free)+1):
  for ss in itertools.combinations(free,k):
   black=set(ss);ntried+=1
   if any(ring(i,black)!=r for i,r in cl.items()):continue
   if any({i,i+1,i+n,i+n+1}<=black for i in black if i%n<n-1 and i//n<n-1):continue
   reached={ss[0]}
   while True:
    nxt=reached|(set.union(*(neighbors[i] for i in reached))&black)
    if nxt==reached:break
    reached=nxt
   if reached==black:ans.append([int(i in black) for i in range(N)])
 assert len(ans)==1 and ans==sol
 out.append(dict(n=n,clues=list(cl),solution=ans[0]));print(n,'exhaustive unconstrained assignments',ntried,'one exact ring/2x2/connectivity solution')
print(json.dumps(out))
