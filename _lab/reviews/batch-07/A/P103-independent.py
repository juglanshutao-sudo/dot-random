import sys,json,csv,math,subprocess,itertools
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as P
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text());rows=arc['rows'];assert len(rows)==2592
polys={'linear':P([0,1]),'cubic':P([0,0,3,-2]),'quintic':P([0,0,0,10,-15,6])}
def lattice(seed):
 vals=[]
 for _ in range(25):
  seed=(1664525*seed+1013904223)%2**32;vals.append(seed/2**32)
 return np.array(vals).reshape(5,5)
# Independent polynomial in local normal coordinate, derivative via coefficient operator,
# and one-sided finite difference weights from moment-matching linear systems.
def weights(nodes,n):
 a=np.array([[v**i for v in nodes] for i in range(len(nodes))]);b=np.zeros(len(nodes));b[n]=math.factorial(n);return np.linalg.solve(a,b)
wl1=weights([0,-1,-2],1);wr1=weights([0,1,2],1);wl2=weights([0,-1,-2,-3],2);wr2=weights([0,1,2,3],2)
worst=0
cases=[dict(seed=seed,mode=m,axis=axis,k=k,j=j,t=t,h=h) for seed,m,axis,k,j,t,h in itertools.product([0,4294967295],polys,['x','y'],[1,3],[0,3],[0.,1.],[.01,.002])]
js="const c=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(r=>({...r,...c.seam(c.lattice(r.seed),r.axis,r.k,r.j,r.t,r.mode,r.h)}))))"
extra=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps(cases).encode()))
for r in rows+extra:
 g=lattice(r['seed']);k=r['k'];j=r['j'];t=r['t'];h=r['h'];m=r['mode'];w=polys[m]
 if r['axis']=='y':g=g.T
 val=np.array([g[j,k-1:k+2],g[j+1,k-1:k+2]]).T@np.array([1-w(t),w(t)])
 a,b,c=val
 left=P([a])+(b-a)*w;right=P([b])+(c-b)*w
 exp=dict(l1=left.deriv()(1),r1=right.deriv()(0),l2=left.deriv(2)(1),r2=right.deriv(2)(0))
 exp.update(fdL1=wl1@left(1+h*np.array([0,-1,-2]))/h,fdR1=wr1@right(h*np.array([0,1,2]))/h,fdL2=wl2@left(1+h*np.array([0,-1,-2,-3]))/h**2,fdR2=wr2@right(h*np.array([0,1,2,3]))/h**2)
 for a,b,c in [('jump1','l1','r1'),('jump2','l2','r2'),('fdJump1','fdL1','fdR1'),('fdJump2','fdL2','fdR2')]:exp[a]=abs(exp[b]-exp[c])
 for key,v in exp.items():
  delta=abs(v-r[key]);worst=max(worst,delta);assert delta<(3e-8 if key.startswith('fd') else 1e-12),(r,key,delta)
for mode in polys:
 a=[r for r in rows if r['mode']==mode];print(mode,len(a),'max analytic',max(r['jump1'] for r in a),max(r['jump2'] for r in a),'max FD',max(r['fdJump1'] for r in a),max(r['fdJump2'] for r in a))
csvrows=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(csvrows)==len(rows)
for a,b in zip(csvrows,rows):assert all((float(a[k])==v if isinstance(v,(int,float)) else a[k]==v) for k,v in b.items())
print(len(rows),'archived +',len(extra),'extra corner-endpoint/seed/h rows independent polynomial differentiation and one-sided moment weights, archive CSV exact, max float diff',worst)
