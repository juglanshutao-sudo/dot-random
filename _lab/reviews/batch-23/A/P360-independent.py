import sys,json,subprocess,math
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);cases=[(t,b,c) for t in [0,30,45,90,180,270,360]for b in [[0,0],[.4,.2],[1,0],[-2,2]]for c in [-1.5,-1,0,.7,1,1.5]]
# independent Hermitian congruence of generalized circle under homogeneous inverse transform
source=[(1,[0,0],-1)]+[(0,B,-k)for k in range(-2,3)for B in [[.5,0],[0,.5]]]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');let cases=JSON.parse(process.argv[1]),src=JSON.parse(process.argv[2]);console.log(JSON.stringify(cases.map(([t,b,c])=>{try{let z=M.model(t,b,c),p=[[0,0],[1,0],[-1,0],[.5,.5],[-2,2]],w=p.map(x=>z.forward(x));return {w,q:w.map(v=>v?z.inverse(v):null),g:src.map(x=>z.cline(...x))}}catch(e){return {error:e.message}}})))",json.dumps(cases),json.dumps(source)],cwd=p))
for (t,b,c),r in zip(cases,data):
 a=np.exp(1j*math.radians(t));B=complex(*b);det=a-c*B
 if abs(det)<1e-8:assert 'error'in r;continue
 assert 'error'not in r
 for x,w,q in zip([0,1,-1,.5+.5j,-2+2j],r['w'],r['q']):
  den=c*x+1
  if abs(den)<1e-12:assert w is None;continue
  expected=(a*x+B)/den;assert abs(complex(*w)-expected)<1e-11
  if q:assert abs(complex(*q)-x)<1e-10
 T=np.array([[1,-B],[-c,a]])
 for (A,beta,C),g in zip(source,r['g']):
  beta=complex(*beta);H=np.array([[A,beta],[beta.conjugate(),C]]);G=T.conj().T@H@T
  assert abs(G[0,0].real-g['A'])<1e-11 and abs(G[1,0]-complex(*g['D']))<1e-11 and abs(G[1,1].real-g['C'])<1e-11
  if abs(G[0,0])<1e-12:assert g['type']=='line'
  else:
   assert g['type']=='circle';center=-G[0,1]/G[0,0];rad=math.sqrt(max(0,abs(center)**2-(G[1,1]/G[0,0]).real))
   assert abs(complex(*g['center'])-center)<1e-9 and abs(g['radius']-rad)<1e-8
print(len(cases),'model configurations; 11 source generalized circles each; direct complex/Hermitian matrix oracle PASS')
