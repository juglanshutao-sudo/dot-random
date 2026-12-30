from fractions import Fraction as F
from pathlib import Path
import itertools,json,subprocess,math
p=(Path(__file__).resolve().parents[4]/'p340-double-lens')
cases=list(itertools.product([.01,.1,10,-.01,-10,1000],[.02,15,-.1,-15],[0,.3,5,1000],[.01,1,30,1000]))+[(.1,.2,.3,1),(.1,.2,.30000000000000004,1),(10,15,0,6),(-.01,.01,0,1)]
script="const M=require('./model.js');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>{let z=M.solve(...x);return [z,M.ray(z,.23,-.015)]})))"
rows=json.loads(subprocess.check_output(['node','-e',script,json.dumps(cases)],cwd=p))
mul=lambda a,b:[[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
L=lambda f:[[1,0],[-1/f,1]]
T=lambda d:[[1,d],[0,1]]
def close(got,ref):
 if ref is None:assert got is None,(got,ref)
 else:assert got is not None and math.isclose(got,float(ref),rel_tol=2e-12,abs_tol=1e-10),(got,ref)
for (f1,f2,d,s),(z,ray) in zip(cases,rows):
 f1,f2,d,s=map(lambda x:F(str(x)),(f1,f2,d,s));m=mul(L(f2),mul(T(d),L(f1)));ms=mul(m,T(s));A,B=m[0];C,D=m[1];Bs,Ds=ms[0][1],ms[1][1]
 refs={'A':A,'B':B,'C':C,'D':D,'Bs':Bs,'Ds':Ds,'bfl':None if C==0 else -A/C,'image':None if Ds==0 else -Bs/Ds,'mag':None if Ds==0 else 1/Ds}
 for k,v in refs.items():close(z[k],v)
 close(ray['y'],A*F('.23')+B*F('-.015'));close(ray['theta'],C*F('.23')+D*F('-.015'))
 assert A*D-B*C==1
print(f'PASS {len(rows)} independent Fraction matrix products, image/focal, exact degeneracy, ray transfer and determinant')
