import json,random,subprocess,itertools
from functools import lru_cache
def ref(a):
 @lru_cache(None)
 def score(i,j):
  if i>j:return 0
  total=sum(a[i:j+1])
  # current player receives total minus opponent's optimal share of remaining interval.
  return total-min(score(i+1,j),score(i,j-1))
 return score
if __name__=='__main__':
 rng=random.Random(6145);cases=[list(q)for n in range(1,8) for q in itertools.product([0,1],repeat=n)]+[[rng.randint(0,10**6)for _ in range(rng.randint(1,40))]for _ in range(64)]+[[0]*40,[1,100,1],[1]]
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(a=>{let s=m.solve(a);return {s,g:m.play(a,s)}})))"
 rows=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),capture_output=True,text=True,check=True).stdout)
 for a,z in zip(cases,rows):
  n=len(a);s=z['s'];score=ref(a)
  for i in range(n):
   for j in range(i,n):
    v=score(i,j);assert s['dp'][i][j]==2*v-sum(a[i:j+1])
    side=s['choice'][i][j];assert (score(i+1,j) if side=='L' else score(i,j-1))==min(score(i+1,j),score(i,j-1))
  g=z['g'];assert g['done'] and g['p1']==score(0,n-1) and g['p1']+g['p2']==sum(a)
  lo,hi=0,n-1;tot=[0,0]
  for i,m in enumerate(g['moves']):
   k=lo if m['side']=='L'else hi;assert m['i']==k and m['v']==a[k]
   if k==lo:lo+=1
   else:hi-=1
   tot[i%2]+=a[k];assert tot==[m['p1'],m['p2']]
 print('PASS',len(cases),'fresh coin games; every interval via minimax optimal absolute share and actual move witness')
