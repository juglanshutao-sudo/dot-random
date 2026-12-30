import random,json,subprocess
rng=random.Random(7728)
case=[]
for i in range(130):
 R,C=rng.randrange(1,21),rng.randrange(1,21);ops=[]
 for _ in range(rng.randrange(101)):
  a,c=sorted([rng.randrange(1,R+1),rng.randrange(1,R+1)]);b,d=sorted([rng.randrange(1,C+1),rng.randrange(1,C+1)])
  ops.append([a,b,c,d,rng.randrange(-1000000,1000001)])
 case.append([R,C,rng.randrange(-1000000,1000001),ops])
case += [[1,1,1000000,[[1,1,1,1,1000000]]*100],[20,20,-1000000,[[1,1,20,20,-1000000]]*100]]
js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(c=>m.run(...c))))"
r=json.loads(subprocess.run(['node','-e',js],input=json.dumps(case),capture_output=True,text=True,check=True).stdout)
for (R,C,base,ops),z in zip(case,r):
 # Direct indicator sum including sentinel zeros and second difference inversion.
 D=[[sum(v for a,b,c,d,v in ops if a<=i<=c and b<=j<=d) for j in range(1,C+2)]for i in range(1,R+2)]
 assert z['delta']==D
 final=[[v+base for v in row[:C]]for row in D[:R]]
 assert z['final']==z['naive']==final
 diff=[[D[i][j]-(D[i-1][j] if i else 0)-(D[i][j-1] if j else 0)+(D[i-1][j-1] if i and j else 0) for j in range(C+1)]for i in range(R+1)]
 assert z['diff']==diff
 assert z['cornerWrites']==4*len(ops) and z['naiveWrites']==sum((c-a+1)*(d-b+1) for a,b,c,d,v in ops)
print('PASS',len(case),'fresh direct indicator rectangles and inverse finite differences incl sentinels/maximum signed sums')
