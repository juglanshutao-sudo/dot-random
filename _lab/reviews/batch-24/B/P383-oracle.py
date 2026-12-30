import random,json,subprocess
r=random.Random(574);Q=[[[10**30-1]*256,[-10**30+1]*256],[[0],[1]]]
for i in range(100):
 n=2**r.randrange(9);Q.append([[r.randrange(-10**30+1,10**30) for j in range(n)] for k in range(2)])
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(a=>M.solve(...a.map(r=>r.map(BigInt)))),(_,v)=>typeof v==='bigint'?String(v):v))"],input=json.dumps([[[str(v) for v in x] for x in q] for q in Q]).encode()))
for (a,b),z in zip(Q,R):
 n=len(a);out=[sum(a[i]*b[i^k] for i in range(n)) for k in range(n)]
 assert list(map(int,z['fast']))==out==list(map(int,z['direct']))
 f=lambda a:[sum(x*(-1 if (k&i).bit_count()%2 else 1) for i,x in enumerate(a)) for k in range(n)]
 fa,fb=f(a),f(b)
 assert list(map(int,z['fx']))==fa and list(map(int,z['fy']))==fb and list(map(int,z['prod']))==[x*y for x,y in zip(fa,fb)]
print('PASS 102 independent exact integer XOR convolution and explicit Hadamard parity matrix, 256×30 digits')
