import json,itertools,random,subprocess
from pathlib import Path
def check(q):
 A=q['A'];n=len(A)
 # Maximum clique equals independent maximum independent set in complement via exact subset bit recurrence.
 conflict=[sum(1<<j for j in range(n) if j!=i and not A[i][j])for i in range(n)]
 ok=[True]+[False]*((1<<n)-1);best=0
 for m in range(1,1<<n):
  bit=m&-m;i=bit.bit_length()-1;rest=m^bit
  ok[m]=ok[rest] and not (conflict[i]&rest)
  if ok[m]:best=max(best,m.bit_count())
 assert len(q['best'])==len(q['exact'])==best and q['subsets']==2**n
 for a in [q['best'],q['exact']]:assert len(a)==len(set(a)) and all(A[i][j] for i,j in itertools.combinations(a,2))
 return best
if __name__=='__main__':
 r=json.loads(Path('evidence/experiment.json').read_text())
 for q in r:check(q)
 rng=random.Random(285)
 A=[]
 for i in range(24):
  n=rng.randint(1,14);a=[[False]*n for _ in range(n)]
  for j,k in itertools.combinations(range(n),2):a[j][k]=a[k][j]=rng.random()<.5
  A.append(a)
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(a=>({A:a,...m.solve(a)}))))"
 z=json.loads(subprocess.run(['node','-e',js],input=json.dumps(A),text=True,capture_output=True,check=True).stdout)
 for q in z:check(q)
 print('PASS',len(r),'archived +',len(z),'fresh graph optima via complement independent-set bit recurrence, both witnesses')
