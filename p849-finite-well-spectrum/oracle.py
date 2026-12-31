from pathlib import Path
import json,subprocess,csv,numpy as np
from scipy.linalg import eigh_tridiagonal
b=Path(__file__).resolve().parent
qs=[.2,.6,1.58,2,3.6,5,8]
rows=[]
for q in qs:
 js=json.loads(subprocess.check_output(['node','-e',f"console.log(JSON.stringify(require('./model.js').solve({{q:{q}}}).states))"],cwd=b))
 for L in [8,16,32]:
  for m in [16,32,64,128]:
   h=1/m;x=-L+h*(np.arange(2*L*m)+.5)
   diag=2/h**2-np.where(abs(x)<1,q*q,0)
   vals=eigh_tridiagonal(diag,np.full(len(x)-1,-1/h**2),select='v',select_range=(-q*q-1,-1e-12),eigvals_only=True)
   for i,s in enumerate(js):
    v=float(vals[i]) if i<len(vals) else None
    rows.append([q,L,m,i+1,s['E'],v,abs(v-s['E']) if v is not None else None,len(vals)])
with (b/'evidence/reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['q','half_box','cells_per_unit','state','root_E','fd_E','abs_error','fd_count']);w.writerows(rows)
best=[r for r in rows if r[1]==32 and r[2]==128 and r[0]>=2 and r[6] is not None]
maxerr=max(r[6] for r in best);assert maxerr<.03,maxerr
weak=[r for r in rows if r[0]==1.58 and r[3]==2];assert any(r[5] is None for r in weak)
ground=[r for r in rows if r[0]==3.6 and r[1]==32 and r[3]==1];assert ground[-1][6]<ground[0][6]
out={'cases':len(rows),'max_abs_error_matched_q_ge_2_L32_m128':maxerr,'weak_state_rows':weak,'ground_convergence':ground,'notes':'Cell-centred finite difference, potential edge between grid points; Dirichlet ghost zero at x=±(L+h/2); finite truncation can erase a shallow bound state.'}
(b/'evidence/experiment.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(rows),'actual finite-difference comparisons; deep-state matched error',maxerr,'weak state missing in some finite boxes; ground error decreases')
