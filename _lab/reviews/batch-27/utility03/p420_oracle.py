from decimal import Decimal as D,getcontext
import subprocess,json,random,pathlib,math
getcontext().prec=70
P=(pathlib.Path(__file__).resolve().parents[4]/'p420-bilayer-curvature')
rng=random.Random(420)
cases=[[200,70,1,1,12,23,100,1],[1,500,.01,100,-100,100,200,.01],[500,1,100,.01,100,-100,-200,100],[100,100,1,1,5,5,100,2],[100,100,1,2,-7,-7,0,1],[210,70,.01,.01,12,12.000000000001,1,1]]
for i in range(150):
 cases.append([rng.choice([1,500,round(rng.uniform(1,500),6)]),rng.choice([1,500,round(rng.uniform(1,500),6)]),rng.choice([.01,100,round(rng.uniform(.01,100),6)]),rng.choice([.01,100,round(rng.uniform(.01,100),6)]),round(rng.uniform(-100,100),6),round(rng.uniform(-100,100),6),round(rng.uniform(-200,200),6),rng.choice([.01,100,1.5])])
actual=json.loads(subprocess.check_output(['node','-e','const M=require(process.argv[1]);let a=JSON.parse(require("fs").readFileSync(0,"utf8"));console.log(JSON.stringify(a.map(x=>M.solve(...x))))',str(P/'model.js')],input=json.dumps(cases).encode()))
for vals,z in zip(cases,actual):
 E1,E2,t1,t2,a1,a2,T,b=map(lambda x:D(str(x)),vals)
 layers=[(1000*E1,-t1,D(0),a1),(1000*E2,D(0),t2,a2)]
 # independent integration: direct section stiffness matrix, with thermal force and moment
 A=B=C=F=G=D(0)
 for E,l,h,a in layers:
  q=a*T/D(10**6);I=[(h**(j+1)-l**(j+1))/D(j+1) for j in range(3)]
  A+=E*b*I[0];B+=E*b*I[1];C+=E*b*I[2];F+=E*b*q*I[0];G+=E*b*q*I[1]
 delta=A*C-B*B;e=(F*C-B*G)/delta;k=(A*G-B*F)/delta
 def cmp(x,y):
  assert math.isclose(x,float(y),rel_tol=5e-8,abs_tol=1e-8),(vals,x,str(y))
 cmp(z['kappa'],k);cmp(z['epsInterface'],e);cmp(z['ybar'],B/A);cmp(z['D'],C-B*B/A)
 for r,(E,l,h,a) in zip(z['rows'],layers):
  q=a*T/D(10**6)
  sl=E*(e+k*l-q);sh=E*(e+k*h-q)
  N=b*(h-l)*(sl+sh)/2;M=b*E*((e-q)*(h*h-l*l)/2+k*(h**3-l**3)/3)
  cmp(r['slo'],sl);cmp(r['shi'],sh)
  # residual-based tolerance for extreme cancellation
  assert math.isclose(r['N'],float(N),rel_tol=1e-6,abs_tol=1e-6),(vals,r['N'],str(N))
  assert math.isclose(r['M'],float(M),rel_tol=1e-6,abs_tol=1e-5)
print('PASS 156 independent decimal integrated ABD stiffness and thermal loads, layer stresses N/M')
