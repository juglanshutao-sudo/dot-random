import random,json,subprocess,sympy as sp
r=random.Random(71);Q=[[[0],[0],2],[[2,4],[],7],[[1000000]*32,[-1000000]*32,97]]
for j in range(150):Q.append([[r.randrange(-1000000,1000001) for i in range(r.randrange(33))],[r.randrange(-1000000,1000001) for i in range(r.randrange(33))],r.choice([2,3,5,7,11,31,97])])
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(...x))))"],input=json.dumps(Q).encode()))
x=sp.symbols('x')
for (a,b,p),z in zip(Q,R):
 def poly(a):return sp.Poly.from_list(a[::-1] or [0],x,modulus=p)
 g=sp.gcd(poly(a),poly(b));expected=[] if g.is_zero else [int(c)%p for c in g.all_coeffs()[::-1]]
 assert z['gcd']==expected,(a,b,p,z['gcd'],expected)
 for t in z['trace']:
  A,B,Q_,rem=map(poly,[t['a'],t['b'],t['q'],t['r']])
  assert A==Q_*B+rem and (rem.is_zero or rem.degree()<B.degree())
print('PASS 153 independent SymPy finite-field exact monic gcd and all Euclidean division identities; p2..97, zero, max32')
