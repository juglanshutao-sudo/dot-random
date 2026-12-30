import random,json,subprocess,math
r=random.Random(76);M=10**30-1;Q=[[0,0,0],[0,0,1],[0,M,-M],[M,0,M],[M,M-1,M],[M,-M,-M]]
for i in range(220):
 a,b,c=[r.randrange(-M,M+1) for j in range(3)]
 if i%4==0:a*=2;b*=2;a//=3;b//=3
 if i%5==0:a=0
 if i%7==0:b=0
 Q.append([a,b,c])
O=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(...x.map(BigInt))),(_,v)=>typeof v==='bigint'?String(v):v))"],input=json.dumps([[str(v) for v in a] for a in Q]).encode()))
for (a,b,c),z in zip(Q,O):
 g=math.gcd(a,b)
 if g==0:assert z['kind']==('all' if c==0 else 'none');continue
 assert int(z['g'])==g
 if c%g:assert z['kind']=='none';continue
 assert z['kind']=='line'
 x,y,dx,dy=map(lambda k:int(z[k]),['x','y','dx','dy'])
 assert a*x+b*y==c and dx==b//g and dy==-a//g and math.gcd(dx,dy)==1
 for k in [-100000,0,100000]:assert a*(x+k*dx)+b*(y+k*dy)==c
 for t in z['rows']:
  rr,ss,q,rem=map(lambda k:int(t[k]),['r','s','q','rem']);assert rr==ss*q+rem and 0<=rem<ss
print('PASS 226 independent gcd divisibility and exact general-solution lattice, ±30digit, zero coefficients')
