# independent analytic implicit circle determinants, compare JS data from Node
import json,subprocess,numpy as np
s=subprocess.check_output(['node','-e',"""const C=require('./core');let seed=872,out=[];function r(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}for(let i=0;i<1000;i++){let l=[[0,0],[1,0],[-1,4],[2*r()-.8,r()*3+.2]],s=C.calc(l);if(s.valid)out.push({l,...s})}console.log(JSON.stringify(out))"""])
ds=json.loads(s);worst=0
for d in ds:
 L=d['l'];pts={}
 for i in range(4):
  for j in range(i+1,4):pts[i,j]=np.linalg.solve([[L[i][0],-1],[L[j][0],-1]],[-L[i][1],-L[j][1]])
 for i,j,k in [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]:
  p=np.array([pts[i,j],pts[i,k],pts[j,k]]);coeff=np.linalg.solve(np.column_stack([p,np.ones(3)]),-np.sum(p*p,axis=1));M=np.array(d['M']);res=abs(M@M+coeff[:2]@M+coeff[2]);scale=1+M@M+sum(abs(coeff));worst=max(worst,res/scale);assert res/scale<1e-8
print(len(ds),'four-line constructions, independent determinant normalized max',worst)
