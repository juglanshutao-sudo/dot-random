"""Independent finite-stack reflection/transmission oracle: solve wave continuity at every interface, not transfer matrix multiplication."""
import numpy as np, subprocess, json, csv
from pathlib import Path
def solve(f,z,s,N):
    Z=np.array([1,z]*N,dtype=float)
    d=np.array([np.pi*f*(1+s)/2,np.pi*f*(1-s)/2]*N)
    m=len(Z); mat=np.zeros((2*m+2,2*m+2),dtype=complex); rhs=np.zeros(2*m+2,dtype=complex);ri=2*m;ti=ri+1
    # left lead incident=1 reflected=r, variables A/B are forward/backward pressure at left of each layer
    mat[0,:2]=[1,1];mat[0,ri]=-1;rhs[0]=1
    mat[1,:2]=[1/Z[0],-1/Z[0]];mat[1,ri]=1;rhs[1]=1
    for j in range(m-1):
        ep,em=np.exp(-1j*d[j]),np.exp(1j*d[j]);k=2*j; row=2+2*j
        mat[row,k:k+4]=[ep,em,-1,-1]
        mat[row+1,k:k+4]=[ep/Z[j],-em/Z[j],-1/Z[j+1],1/Z[j+1]]
    ep,em=np.exp(-1j*d[-1]),np.exp(1j*d[-1]);k=2*m-2;row=2*m
    mat[row,k:k+2]=[ep,em];mat[row,ti]=-1
    mat[row+1,k:k+2]=[ep/Z[-1],-em/Z[-1]];mat[row+1,ti]=-1
    out=np.linalg.solve(mat,rhs)
    return abs(out[ti])**2,abs(out[ri])**2,float(np.max(np.abs(mat@out-rhs)))
rng=np.random.default_rng(881)
cases=[[float(f),float(z),float(s),int(N)] for f,z,s,N in zip(rng.uniform(0,3,120),rng.uniform(1,6,120),rng.uniform(-.4,.4,120),rng.integers(1,13,120))]
cases.extend([[1,3,0,N] for N in range(1,13)]+[[0,6,.4,12],[1,1,-.2,12],[2,6,0,12]])
code="const M=require('./model.js');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(a=>M.evalStack(...a))))"
res=json.loads(subprocess.check_output(['node','-e',code,json.dumps(cases)],text=True))
rows=[];errs=[];resids=[]
for c,p in zip(cases,res):
    t,r,resid=solve(*c);err=max(abs(t-p['T']),abs(r-p['R']));errs.append(err);resids.append(resid)
    rows.append([*c,t,r,p['T'],p['R'],err])
    assert err<1e-10, (c,err)
    assert abs(t+r-1)<1e-10
with open('evidence/reference.csv','w',newline='')as out:
    writer=csv.writer(out);writer.writerow(['f/f0','impedance_ratio','phase_asymmetry','N','continuity_T','continuity_R','matrix_T','matrix_R','max_absolute_difference']);writer.writerows(rows)
experiment=[]
for N in [1,2,4,6,8,12]:
    for f in [0.25,1.0,2.0]:
        t,r,_=solve(f,3,0,N)
        experiment.append({'f_over_f0':f,'N':N,'T':t,'R':r})
data={'cases':len(cases),'max_absolute_difference':max(errs),'max_continuity_residual':max(resids),'fixed_ratio_3_phase_balanced':experiment,'scope':'ideal 1D lossless normalized pressure/velocity, normal incidence, equal impedance leads; independent global linear system vs transfer matrix'}
Path('evidence/experiment.json').write_text(json.dumps(data,indent=2)+'\n')
print('PASS',len(cases),'independent linear systems; maximum |matrix power−global solve power|',max(errs),'maximum continuity residual',max(resids))
