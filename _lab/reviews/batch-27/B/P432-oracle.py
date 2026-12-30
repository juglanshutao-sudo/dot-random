import random,json,subprocess
r=random.Random(78);Q=[[0,[]],[0,[[1]]],[40,[[int(i==j) for j in range(40)]+[i%2] for i in range(40)]],[40,[[0]*40+[1]]*60]]
for i in range(170):
 n=r.randrange(0,13);m=r.randrange(0,20);Q.append([n,[[r.randrange(2) for j in range(n+1)] for j in range(m)]])
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(...x))))"],input=json.dumps(Q).encode()))
def mask(x):return sum(v<<i for i,v in enumerate(x))
for (n,A),z in zip(Q,R):
 a=[mask(row[:n]) for row in A];rhs=[r[-1] for r in A]
 if n<=12:expected={x for x in range(1<<n) if all((x&v).bit_count()%2==b for v,b in zip(a,rhs))}
 else:expected=None
 # independent rank via highest-bit elimination in bitsets
 piv={}
 for v in a:
  while v:
   k=v.bit_length()-1
   if k in piv:v^=piv[k]
   else:piv[k]=v;break
 assert z['rank']==len(piv)
 if z['ok']:
  p=mask(z['particular']);B=list(map(mask,z['basis']));assert len(B)==n-len(piv)
  assert all((p&v).bit_count()%2==b for v,b in zip(a,rhs))
  assert all(not (t&v).bit_count()%2 for t in B for v in a)
  if expected is not None:
   got={p}
   for b in B:got|={x^b for x in got}
   assert got==expected and len(got)==2**len(B)
 else:
  if expected is not None:assert not expected
  v=b=0
  for j in z['certificate']:v^=a[j];b^=rhs[j]
  assert (v,b)==(0,1)
print('PASS 174 independent bitset ranks, exhaustive small affine solution sets and contradiction certificates, n40/m60 boundaries')
