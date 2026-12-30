import random,json,subprocess
r=random.Random(81);M=10**30-1;Q=[[[M,-M],1],[[-M,M]*128,8],[[M]*256,8],[[0,-1],1],[[1],0]]
for i in range(160):
 m=r.randrange(9);n=2**m;Q.append([[r.randrange(-M,M+1) for j in range(n)],r.randrange(m+1)])
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([a,l])=>{let x=M.forward(a.map(BigInt),l);return [x,M.inverse(x.output,l)]}),(_,v)=>typeof v==='bigint'?String(v):v))"],input=json.dumps([[[str(v) for v in a],l] for a,l in Q]).encode()))
for (a,l),(f,b) in zip(Q,R):
 c=a[:];details=[]
 for i in range(l):
  even=c[::2];odd=c[1::2];d=[y-x for x,y in zip(even,odd)];c=[(x+y)//2 for x,y in zip(even,odd)]
  details.insert(0,d);z=f['trace'][i]
  assert list(map(int,z['coarse']))==c and list(map(int,z['detail']))==d
 assert list(map(int,f['output']))==c+[v for d in details for v in d]
 assert list(map(int,b['output']))==a
assert int(R[0][0]['output'][1])==-2*M
bad=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify([()=>M.forward([10n**30n],0),()=>M.inverse([2n*(10n**30n-1n),2n*(10n**30n-1n)],1)].map(f=>{try{f();return false}catch(e){return true}})))"]))
assert bad==[True,True]
print('PASS 165 exact independent floor-average/diff all lifting levels; source max30 digits&31-digit legal coeff roundtrip, reject out-of-domain source and inverse reconstruction')
