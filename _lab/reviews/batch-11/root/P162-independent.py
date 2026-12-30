from pathlib import Path
import sys,subprocess,json,random,numpy as np
p=Path(sys.argv[1]);r=random.Random(162);cols=['s','r','c','planet'];cases=[]
for i in range(90):
 S,P,Q=[r.randint(8,130) for _ in range(3)]; R=S+P+Q
 d=dict(S=S,P=P,Q=Q,R=R,unknown=cols[i%3],s=r.randint(-5000,5000),r=r.randint(-5000,5000),c=r.randint(-5000,5000));cases.append(d)
out=json.loads(subprocess.check_output(['node','-e',"let M=require('./model.js');let fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p))
for a,z in zip(cases,out):
 S,P,Q,R=[a[k] for k in ['S','P','Q','R']]
 mat=[[S,0,-S-P,P],[0,R,Q-R,-Q]];b=[0,0]
 for v in ['s','r','c']:
  if v!=a['unknown']:
   row=[0]*4;row[cols.index(v)]=1;mat.append(row);b.append(a[v])
 y=np.linalg.solve(mat,b);assert np.max(np.abs(y-np.array([z[v] for v in cols])))<1e-7
 assert abs(z['res1'])<1e-7 and abs(z['res2'])<1e-7
print('90 independent NumPy linear-system constrained rotation cases, all three choices of unknown, PASS')
