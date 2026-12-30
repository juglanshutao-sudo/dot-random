from native import *
import numpy as np,math
from scipy.integrate import solve_ivp
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for mu,h in [(0,.05),(1.7,.025),(8,.00625)]:
   p.fill('#mu',str(mu));p.select_option('#h', {'0.05':'.05','0.025':'.025','0.00625':'.00625'}[str(h)])
   assert p.locator('#rows tr').count()==0;p.click('#solve');assert p.locator('#rows tr').count()==3
   row=list(map(float,p.locator('#rows tr').last.locator('td').all_inner_texts()))
   ref=solve_ivp(lambda t,u:[u[1],mu*(1-u[0]**2)*u[1]-u[0]],(0,12),[2,0],t_eval=[12],rtol=1e-11,atol=1e-13).y[:,0]
   assert np.allclose(row[1:3],ref,rtol=3e-5,atol=2e-5),(row,ref)
   assert p.locator('#chart polyline').count()==1 and p.locator('#phase polyline').count()==1
  p.fill('#mu','9');p.click('#solve');assert p.locator('#rows tr').count()==0
  done(p,e,req,w,'3 fresh controls including harmonic/mu=8, finest probe independent integration, stale/invalid')
