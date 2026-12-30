import sys,json,subprocess,functools
from pathlib import Path
p=Path(sys.argv[1])
js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>{let v=m.generate(...l);return {v,solutions:m.enumerate(v)}})))"
levels=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
def solve(l,fixed=()):
 w,h,n,num=(l[x] for x in ['w','h','n','nums'])
 inv={(i,j):k for k,(i,j) in enumerate((i,j) for i in range(n+1) for j in range(i,n+1))}
 def typ(i,j):return inv[tuple(sorted((num[i],num[j])))]
 a=[[(j,typ(i,j)) for j in range(w*h) if abs(i%w-j%w)+abs(i//w-j//w)==1] for i in range(w*h)]
 free=(1<<(w*h))-1;used=0
 for i,j in fixed:free^=(1<<i)|(1<<j);used|=1<<typ(i,j)
 @functools.lru_cache(None)
 def rec(mask,u):
  if not mask:return [()]
  i=(mask&-mask).bit_length()-1;out=[]
  for j,t in a[i]:
   if mask>>j&1 and not u>>t&1:
    for s in rec(mask^((1<<i)|(1<<j)),u|(1<<t)):out.append(((i,j),)+s)
  return out
 return rec(free,used)
for row in levels:
 l=row['v'];w,h,n,num=(l[x] for x in ['w','h','n','nums'])
 s=solve(l);assert len(s)==len(row['solutions'])==1
 good=set(map(frozenset,s[0]));assert good==set(map(frozenset,row['solutions'][0]))
 edges=[(i,j) for i in range(w*h) for j in range(i+1,w*h) if abs(i%w-j%w)+abs(i//w-j//w)==1]
 wrong=[e for e in edges if frozenset(e) not in good]
 assert all(not solve(l,[e]) for e in wrong)
 print(w,h,'unique tiling',len(s[0]),'first wrong pair dead end',len(wrong))
