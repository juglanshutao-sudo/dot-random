from pathlib import Path
import json,csv,subprocess
import mpmath as mp
mp.mp.dps=70
root=Path(__file__).parent
grid=[dict(eta=e,u=u) for e in [.5,.6,.67,.8,.9,.95] for u in [0,1e-12,1e-8,1e-5,.001,.01,.05,.2,.4,.6,.8,1]]
out=json.loads(subprocess.check_output(['node','-e','const {solve}=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))',json.dumps(grid)],cwd=root))
rows=[]
for p,a in zip(grid,out):
 eta,u=mp.mpf(p['eta']),mp.mpf(p['u']);tc=mp.asin(eta);theta=tc+(mp.pi/2-tc)*u
 c=0 if u==1 else mp.cos(theta)
 g=0 if u==0 else mp.sqrt(mp.sin(theta)**2-eta**2)
 # Solve two equations t=1+r, A(1-r)=i gamma t, using independent complex linear system.
 def phase(A):
  r,t=mp.lu_solve(mp.matrix([[1,-1],[A,1j*g]]),mp.matrix([-1,A]))
  return -180 if u==1 else mp.arg(r)*180/mp.pi
 ps,pp=phase(c),phase(eta**2*c)
 err=max(abs(ps-a['values'][0]),abs(pp-a['values'][1]));assert err<1e-8
 if u==0:assert a['values'][3] is None
 else: assert abs(mp.mpf(a['values'][3])-1/g)/(1/g)<1e-8
 rows.append([p['eta'],p['u'],float(ps),float(pp),a['values'][0],a['values'][1],float(pp-ps),float(err),float(abs(ps-a['rows'][3][1])),float(abs(pp-a['rows'][4][1]))])
with (root/'evidence/reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['eta','u','mp_TE_phase','mp_TM_phase','JS_TE','JS_TM','TM_minus_TE','phase_model_error','TE_critical_approx_error','TM_critical_approx_error']);w.writerows(rows)
report={'grid_cases':len(rows),'max_model_phase_error_deg':max(r[-3]for r in rows),'max_near_critical_approx_error_at_u_le_1e_5':max(r[-1]for r in rows if r[1]<=1e-5),'max_critical_approx_error_deg':max(r[-1]for r in rows),'scope':'finite lossless nonmagnetic TIR phase cases; not all angles and media'}
(root/'evidence/experiment.json').write_text(json.dumps(report,indent=2))
print('PASS',len(rows),'mpmath 70-digit boundary matrix references',report)
