from pathlib import Path
import json,subprocess,numpy as np,csv
b=Path(__file__).resolve().parent
rows=[]
for z in [-5,-2,0,1,3,5]:
 for L in [4,8,12,20]:
  for N in [64,128,256]:
   dx=2*L/N;x=-L+dx*np.arange(N);r2=x[:,None]**2+x[None,:]**2
   k=2*np.pi*np.fft.fftfreq(N,dx);k2=k[:,None]**2+k[None,:]**2
   f0=np.exp(-r2)
   u=np.fft.ifft2(np.fft.fft2(f0)*np.exp(-1j*z*k2/4))
   exact=np.exp(-r2/(1+1j*z))/(1+1j*z)
   central=r2<=4
   err=float(np.max(abs(u[central]-exact[central])))
   power=float(np.sum(abs(u)**2)*dx**2)
   initial=float(np.sum(abs(f0)**2)*dx**2)
   js=json.loads(subprocess.check_output(['node','-e',f"console.log(JSON.stringify(require('./model.js').solve({{z:{z},r:0}})))"],cwd=b))
   assert abs(js['values'][1] - abs(exact[N//2,N//2])**2)<1e-12
   assert abs(js['rows'][1][1] - np.angle(exact[N//2,N//2]))<1e-12
   centerPhase=float(np.angle(u[N//2,N//2]))
   rows.append([z,L,N,err,power,initial,abs(power-initial),centerPhase,float(-np.arctan(z)),abs(centerPhase+np.arctan(z))])
with (b/'evidence/reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['z','half_box','N','central_max_complex_abs_error','power','initial_power','power_error','center_phase','analytic_phase','phase_error']);w.writerows(rows)
fine=[r for r in rows if r[1]==20 and r[2]==256]
small=[r for r in rows if r[1]==4 and r[2]==256 and r[0]==5][0]
out={'cases':len(rows),'fine_max_complex_error':max(r[3] for r in fine),'fine_max_phase_error':max(r[-1] for r in fine),'max_power_difference':max(r[6] for r in rows),'small_box_z5':small}
assert out['fine_max_complex_error']<1e-10,out
assert small[3]>.01,small
assert out['max_power_difference']<1e-10
(b/'evidence/experiment.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(rows),'actual FFT grids; fine field error',out['fine_max_complex_error'],'small-box z5 error',small[3],'; power conservation',out['max_power_difference'])
