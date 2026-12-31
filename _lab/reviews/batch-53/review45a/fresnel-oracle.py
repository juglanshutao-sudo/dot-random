import cmath,math
import numpy as np
def oracle(n1,n2,theta,lam):
 s=math.sin(theta);c=math.cos(theta);k0=2*math.pi/lam
 kz1=k0*n1*c;kz2=cmath.sqrt((k0*n2)**2-(k0*n1*s)**2+0j)
 # solve incident + reflected = transmitted, forward-minus-reflected derivative matching:
 # TE E tangential; TM H tangential scaled permittivity admittance.
 rt=[]
 for a,b in [(kz1,kz2),(kz1/n1**2,kz2/n2**2)]:
  r,t=np.linalg.solve(np.array([[1,-1],[-a,-b]],complex),np.array([-1,-a],complex))
  rt.append((r,t))
 return rt,kz2
