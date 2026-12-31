from pathlib import Path
import sys,hashlib,json,subprocess,random,runpy
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
h=runpy.run_path(str(Path(__file__).with_name('fagnano-oracle.py')));orthic,perimeter,check=[h[k] for k in ['orthic','perimeter','check']]
rng=random.Random(289);cases=[]
for i in range(240):
 A=np.array([rng.uniform(-3,3),rng.uniform(-3,3)])
 B=A+np.array([rng.uniform(.5,5),0]);m=B[0]-A[0];C=A+np.array([m*rng.uniform(.05,.95),m*rng.uniform(.05,2)])
 # transform entire fixture by arbitrary rotation / reflection / scale and shift
 a=rng.uniform(-3.14,3.14);R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
 if i%2:R[1]*=-1
 t=np.array([rng.uniform(0,1) for _ in range(3)])
 cases.append([(R@v).tolist() for v in [A,B,C]]+[t.tolist()])
cases += [[[0,0],[4,0],[2,0],[.2,.4,.7]],[[0,0],[4,0],[0,0],[.2,.4,.7]],[[0,0],[4,0],[0,3],[.2,.4,.7]]]
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(q=>m.calc(...q))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases)]));acute=0;optimized=0
for q,d in zip(cases,out):
 A,B,C=map(np.asarray,q[:3]);t=q[3];a=np.linalg.norm(B-C);b=np.linalg.norm(C-A);c=np.linalg.norm(A-B);valid=abs(np.linalg.det(np.stack((B-A,C-A))))>1e-9
 assert d['valid']==valid and abs(perimeter(A,B,C,t)-d['trialPer'])<1e-10
 if not valid:assert d['orthicPer'] is None and not d['acute'];continue
 x=orthic(A,B,C);isacute=all(1e-10<v<1-1e-10 for v in x);assert d['acute']==isacute
 np.testing.assert_allclose(x,d['params'],atol=1e-10)
 if isacute:
  acute+=1;expected=perimeter(A,B,C,x)
  angleA=np.arccos(np.dot(B-A,C-A)/(b*c));height=abs(np.linalg.det(np.stack((B-A,C-A))))/a
  assert abs(expected-2*height*np.sin(angleA))<1e-9 and abs(d['orthicPer']-expected)<1e-9 and d['trialPer']>=expected-1e-10
  if acute<=25:
   check(A,B,C);optimized+=1
print(len(cases),'geometry fixtures with independent perpendicular projections and reflection lower-bound',acute,'acute;',optimized,'independent minimizer cross-checks')
