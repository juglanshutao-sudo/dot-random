import json,random,subprocess
from fractions import Fraction as F
rng=random.Random(75)
Q=[[[0]],[[10**30-1 if i==j else 0 for j in range(12)] for i in range(12)]]
for i in range(180):
 n=rng.randrange(1,13);A=[[rng.randint(-99,99) if i%2 else rng.randrange(-10**30+1,10**30) for j in range(n)] for k in range(n)]
 if n>1 and i%5==0:A[-1]=A[0][:]
 if n>1 and i%7==0:A[0][0]=0
 Q.append(A)
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(a=>M.solve(a.map(r=>r.map(BigInt)))),(_,x)=>typeof x==='bigint'?String(x):x))"],input=json.dumps([[[str(v) for v in row] for row in a] for a in Q]).encode()))
for A,z in zip(Q,R):
 B=[list(map(F,a)) for a in A];n=len(B);d=F(1)
 for k in range(n):
  j=next((i for i in range(k,n) if B[i][k]),None)
  if j is None:d=0;break
  if j!=k:B[k],B[j]=B[j],B[k];d=-d
  piv=B[k][k];d*=piv
  for i in range(k+1,n):
   t=B[i][k]/piv
   B[i]=[u-t*v for u,v in zip(B[i],B[k])]
 assert int(z['det'])==d
print('PASS 182 independent exact Fraction determinant, 12x12 max 30-digit inputs and row swaps/singular')
