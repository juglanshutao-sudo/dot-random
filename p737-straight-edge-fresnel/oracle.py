from pathlib import Path
import json,csv,subprocess
from scipy.special import fresnel
root=Path(__file__).parent
grid=[dict(u=u,n=n)for u in [-6,-5.75,-5,-4,-3,-2,-1,-.5,-.1,0,.1,.5,1,2,3,4,5,5.75,6]for n in [16,32,64,128,256,512,1024]]
out=json.loads(subprocess.check_output(['node','-e','const {solve}=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(p=>{let a=solve(p);return {values:a.values,rows:a.rows}})))',json.dumps(grid)],cwd=root))
rows=[]
for p,a in zip(grid,out):
 s,c=fresnel(p['u']);ref=((.5+c)**2+(.5+s)**2)/2
 se=abs(a['values'][0]-ref);me=abs(a['values'][1]-ref)
 if p['n']==1024:
  assert se<.000001
  assert me<.0001
 if p['u']==0:assert a['values'][0]==.25 and a['values'][2] is None
 rows.append([p['u'],p['n'],float(c),float(s),float(ref),a['values'][0],a['values'][1],float(se),float(me)])
with (root/'evidence/reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['u','N','scipy_C','scipy_S','scipy_I','simpson_I','midpoint_I','simpson_error','midpoint_error']);w.writerows(rows)
report={'grid_cases':len(rows),'scope':'finite normalized coordinates −6..6; SciPy Fresnel special function oracle','max_abs_by_n':{str(n):{'simpson':max(r[-2] for r in rows if r[1]==n),'midpoint':max(r[-1] for r in rows if r[1]==n)}for n in [16,32,64,128,256,512,1024]}}
(root/'evidence/experiment.json').write_text(json.dumps(report,indent=2))
print('PASS',len(rows),'SciPy reference grid',report)
