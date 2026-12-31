from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
from scipy.linalg import eigh
d=(Path(__file__).resolve().parents[4]/'p787-euler-column-boundary-modes')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='d251a70c6bbd18d64f94d381361584c42a41141d5e5bb0060434528ab6886407'
n=40; l=1/n
# Cubic Hermite Euler-Bernoulli element bending stiffness and geometric stiffness for unit axial compression.
ke=np.array([[12,6*l,-12,6*l],[6*l,4*l*l,-6*l,2*l*l],[-12,-6*l,12,-6*l],[6*l,2*l*l,-6*l,4*l*l]])/l**3
kg=np.array([[36,3*l,-36,3*l],[3*l,4*l*l,-3*l,-l*l],[-36,-3*l,36,-3*l],[3*l,-l*l,-3*l,4*l*l]])/(30*l)
N=2*(n+1);K=np.zeros((N,N));G=K.copy()
for i in range(n):
 idx=np.arange(2*i,2*i+4);K[np.ix_(idx,idx)]+=ke;G[np.ix_(idx,idx)]+=kg
cases=[dict(type=typ,x=float(j/n)) for typ in range(1,5) for j in range(n+1)]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
for typ,clamped in [(1,[0,N-2]),(2,[0,1]),(3,[0,1,N-2,N-1]),(4,[0,1,N-2])]:
 active=[i for i in range(N) if i not in clamped]
 ev,V=eigh(K[np.ix_(active,active)],G[np.ix_(active,active)],subset_by_index=[0,0]);mode=np.zeros(N);mode[active]=V[:,0];values=mode[::2];values*=np.sign(values[np.argmax(abs(values))]);values/=max(abs(values))
 exact=np.array([out[(typ-1)*(n+1)+i]['values'][3] for i in range(n+1)])
 exact/=max(abs(exact))
 assert abs(ev[0]-out[(typ-1)*(n+1)]['values'][0])/ev[0]<2e-5,(typ,ev[0],out[(typ-1)*(n+1)]['values'][0])
 assert max(abs(values-exact))<2e-5,(typ,max(abs(values-exact)))
 print('type',typ,'FE eigenvalue',ev[0],'profile max diff',max(abs(values-exact)))
print('Independent 40-element generalized eigenproblem matches all four boundary cases.')
