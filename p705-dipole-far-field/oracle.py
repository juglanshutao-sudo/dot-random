import mpmath as m,json,subprocess,csv
from pathlib import Path
m.mp.dps=70
root=Path(__file__).parent
grid=[dict(r=r,theta=t) for r in [1.1,1.25,1.5,2,3,4,6,8,12,16,32,100,1e6] for t in [0,15,30,45,60,75,89.9,89.999999,89.999999999,90,90.000000001,90.000001,90.1,105,120,135,150,165,180]]
out=json.loads(subprocess.check_output(['node','-e','const {solve}=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))',json.dumps(grid)],cwd=root))
rows=[]
for p,result in zip(grid,out):
 r=m.mpf(p['r']);theta=m.mpf(p['theta']);c=0 if theta==90 else m.cos(theta*m.pi/180)
 v=1/m.sqrt(r*r+1-2*r*c)-1/m.sqrt(r*r+1+2*r*c)
 exact,far,rel,naive=result['values']
 error=abs(m.mpf(exact)-v);cancel=abs(m.mpf(naive)-v);approx=abs(m.mpf(far)-v)
 assert error<=max(m.mpf('1e-26'),abs(v)*m.mpf('1e-7')), (p,error,v)
 if v: assert abs(m.mpf(rel)-approx/abs(v))<m.mpf('1e-7')
 else: assert rel is None
 rows.append([p['r'],p['theta'],float(v),exact,far,naive,float(error),float(cancel),float(approx)])
with (root/'evidence/reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['r','theta','ref70digit','stable','far','naive','stable_abs_error','naive_abs_error','far_abs_error']);w.writerows(rows)
report={'grid_cases':len(rows),'max_stable_error':max(r[-3] for r in rows),'max_naive_error':max(r[-2] for r in rows),'max_far_error':max(r[-1] for r in rows),'cancellation_cases':sum(1 for r in rows if r[2]!=0 and r[5]==0),'scope':'finite illustrative grid, not an error bound'}
(root/'evidence/experiment.json').write_text(json.dumps(report,indent=2))
print('PASS',len(rows),'70-digit oracle comparisons',report)
