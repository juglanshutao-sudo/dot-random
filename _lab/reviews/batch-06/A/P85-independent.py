import sys,json,subprocess,functools
from pathlib import Path
p=Path(sys.argv[1])
def solutions(cells,fixed=()):
 n=len(cells);a=[]
 for x in cells:
  possible=0
  for j,y in enumerate(cells):
   d=(x['q']-y['q'],x['r']-y['r'])
   if d in [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)] and x['v']+y['v']==5:possible|=1<<j
  a.append(possible)
 state=(1<<n)-1
 for i,j in fixed:
  assert state>>i&1 and state>>j&1 and a[i]>>j&1
  state^=(1<<i)|(1<<j)
 @functools.lru_cache(None)
 def dfs(mask):
  if not mask:return [()]
  i=(mask&-mask).bit_length()-1
  opts=a[i]&mask;out=[]
  while opts:
   j=(opts&-opts).bit_length()-1;opts^=1<<j
   for s in dfs(mask^((1<<i)|(1<<j))):out.append(((i,j),)+s)
  return out
 return dfs(state)
js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>{let g=m.generate(...l);return {R:l[0],...g,solutions:m.enumerate(g.cells)}})))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
for l in out:
 c=l['cells'];R=l['R'];assert len(c)==3*R*(R+1) and len(set((x['q'],x['r']) for x in c))==len(c)
 s=solutions(c);assert len(s)==len(l['solutions'])==1
 assert set(map(frozenset,s[0]))==set(map(frozenset,l['solutions'][0]))
 allpairs=[(i,j) for i,x in enumerate(c) for j,y in enumerate(c) if i<j and (x['q']-y['q'],x['r']-y['r']) in [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)] and x['v']+y['v']==5]
 false=[pair for pair in allpairs if frozenset(pair) not in set(map(frozenset,s[0]))]
 assert all(not solutions(c,[p]) for p in false)
 print('R',R,'cells',len(c),'unique match',len(s[0]),'wrong but local-valid edges',len(false),'all force dead-end')
