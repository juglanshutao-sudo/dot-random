import random,json,subprocess
r=random.Random(547);Q=[[[5]*100,0,99],[list(range(100)),1,99],[list(range(100,0,-1)),0,99],[[1],0,0]]
for i in range(210):
 n=r.randrange(1,101);a=[r.randrange(-3,4) if i%2 else r.randrange(-2**53+1,2**53) for j in range(n)];l=r.randrange(n);u=r.randrange(l,n);Q.append([a,l,u])
O=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(...x))))"],input=json.dumps(Q).encode()))
for (a,l,r),z in zip(Q,O):
 n=len(a);L=[-1]*n;R=L.copy();P=L.copy()
 def build(i,j,p=-1):
  if i>j:return -1
  k=min(range(i,j+1),key=lambda k:(a[k],k));P[k]=p;L[k]=build(i,k-1,k);R[k]=build(k+1,j,k);return k
 root=build(0,n-1)
 assert z['root']==root and z['left']==L and z['right']==R and z['parent']==P and z['rmq']==min(range(l,r+1),key=lambda k:(a[k],k))
print('PASS 214 independent recursive minimum Cartesian trees, complete parents/children & leftmost range minimum, ties/extreme safe ints')
