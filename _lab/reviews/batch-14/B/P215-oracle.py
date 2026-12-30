import json,csv,numpy as np,math
rows=json.load(open('evidence/experiment.json')); assert len(rows)==24
crows=list(csv.DictReader(open('evidence/experiment.csv')))
assert len(crows)==24*153
i=0;errmax=0
for r in rows:
 z=np.array(r['depth']);screen=np.array(r['screen']);xyz=np.c_[screen*z[:,None],z]
 assert np.allclose(xyz,r['xyz'],rtol=0,atol=1e-14)
 errors=[[],[]]
 for s in r['samples']:
  w=np.array(s['w']);P=w@screen
  # independent 4x4 system for affine 3D barycentric coeff and ray depth
  A=np.zeros((4,4));A[:3,:3]=xyz.T;A[:3,3]=-np.r_[P,1];A[3,:3]=1
  solved=np.linalg.solve(A,[0,0,0,1]);uv=solved[1:3]
  aff=w[1:3];errmax=max(errmax,np.linalg.norm(uv-s['correct']))
  assert np.allclose(P,s['P'],rtol=0,atol=1e-14)
  assert np.allclose(aff,s['affine'],rtol=0,atol=1e-14)
  assert np.allclose(uv,s['correct'],rtol=0,atol=1e-12) and np.allclose(uv,s['truth'],rtol=0,atol=1e-12)
  ea=np.linalg.norm(aff-uv);ec=np.linalg.norm(np.array(s['correct'])-np.array(s['truth']))
  assert abs(ea-s['errAffine'])<1e-12 and abs(ec-s['errCorrect'])<1e-14
  errors[0].append(s['errAffine']);errors[1].append(s['errCorrect'])
  c=crows[i];i+=1
  assert int(c['case'])==r['id']
  vals=[*s['w'],*s['P'],*s['affine'],*s['correct'],*s['truth'],s['errAffine'],s['errCorrect']]
  assert [float(v) for k,v in c.items() if k!='case']==vals
 for k,es in zip(['Affine','Correct'],errors):
  assert abs(max(es)-r['max'+k])<1e-14 and abs(math.sqrt(sum(e*e for e in es)/len(es))-r['rmse'+k])<1e-14
print('PASS all 24 cases and',i,'UV points 4x4 independent perspective ray system, max corrected-vs-oracle',errmax,'CSV exact')
# Accepted narrow triangle regression: solve exact ray intersection in high precision
import subprocess
narrow={'screen':[[0,0],[.001,0],[0,.001]],'depth':[12,.2,.2]}
js="const M=require('./core');console.log(JSON.stringify(M.point("+json.dumps(narrow)+",[.5,.5,0])))"
a=json.loads(subprocess.check_output(['node','-e',js]))
assert abs(a['truth'][0]-60/61)<1e-12 and a['errCorrect']<1e-12
print('PASS narrow triangle high depth contrast exact analytic 60/61 regression')
