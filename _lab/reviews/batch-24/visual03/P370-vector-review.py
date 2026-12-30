import subprocess,json,mpmath as mp
from pathlib import Path
mp.mp.dps=100
cases=[['1','1','100','100','100'],['1','2','0','100','0'],['1','2','100','0','200.00000000000003'],['.001','1000','1e6','1e-6','1e-6'],['1000','.001','1e-6','1e-6','1e6'],['1','1','1e6','1e-6','1e6'],['1','1','1e-6','1e6','0']]
# Extract frozen JavaScript content from exact archived HTML; independent mp eigenvectors are oracle.
p=Path(__file__).parent;html=(p/'P370-v0.1.0-input.html').read_text()
import re
m=re.search(r'<script>(const Model=.*?)</script>',html,re.S)
if not m:raise ValueError('frozen model script absent')
s=m[1]+"\nconsole.log(JSON.stringify("+json.dumps(cases)+".map(r=>Model.solve(...r.map(Number)).modes.map(m=>m.shape))))"
out=json.loads(subprocess.check_output(['node','-e',s]))
for row,vs in zip(cases,out):
 m1,m2,k1,kc,k2=map(mp.mpf,row);D=mp.diag([1/mp.sqrt(m1),1/mp.sqrt(m2)]);K=mp.matrix([[k1+kc,-kc],[-kc,k2+kc]]);ev,U=mp.eigsy(D*K*D)
 for i,v in enumerate(vs):
  q=D*U[:,i];q/=max(abs(x) for x in q)
  err=min(mp.norm(q-mp.matrix(v)),mp.norm(q+mp.matrix(v)))
  assert err<1e-10,(row,i,err)
print('Independent frozen full precision normalized mode vectors 14/14 PASS')
