import random,json,subprocess,itertools
r=random.Random(51);Q=[[[1]*16],[[1] for _ in range(16)], [[int(i//3==j) for j in range(5)] for i in range(15)]]
for i in range(140):
 n=r.randint(1,12);m=r.randint(1,12);a=[]
 for k in range(m):
  row=[r.randrange(2) for _ in range(n)]
  if not any(row):row[r.randrange(n)]=1
  a.append(row)
 Q.append(a)
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(Q).encode()))
total=0
for A,z in zip(Q,R):
 m=len(A);n=len(A[0]);masks=[sum(v<<j for j,v in enumerate(row)) for row in A];allmask=(1<<n)-1;expected=set()
 for k in range(1<<m):
  cover=0;sol=[]
  for j in range(m):
   if k>>j&1:
    if cover&masks[j]:break
    cover|=masks[j];sol.append(j)
  else:
   if cover==allmask:expected.add(tuple(sol))
 actual=[tuple(sorted(x)) for x in z['solutions']];assert set(actual)==expected and len(actual)==len(expected)
 assert z['calls']==len(z['trace']);total+=len(expected)
print('PASS 143 independent exhaustive subsets exactly',total,'solutions, no dup, uncovered/duplicate rows/16 bounds')
