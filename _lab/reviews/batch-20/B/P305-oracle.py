import json,csv,math,numpy as np
from scipy.optimize import brentq
rows=json.load(open('evidence/experiment.json'));cs=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==len(cs)==140
rootcache={};maxerr=0
for r,c in zip(rows,cs):
 Bi,Fo,N=r['Bi'],r['Fo'],r['N']
 if Bi not in rootcache:
  # avoid tangent poles with equivalent sin/cos continuous equation
  rootcache[Bi]=np.array([brentq(lambda x:x*math.sin(x)-Bi*math.cos(x),k*math.pi,k*math.pi+math.pi/2,xtol=1e-13) for k in range(128)])
 lam=rootcache[Bi];C=4*np.sin(lam)/(2*lam+np.sin(2*lam));amp=C*np.exp(-lam*lam*Fo)
 for i,t in enumerate(r['terms']):
  assert t['k']==i and abs(t['lambda']-lam[i])<1e-12 and abs(t['C']-C[i])<1e-12 and abs(t['amp']-amp[i])<1e-12
 def stats(size):
  a=amp[:size];l=lam[:size]
  return dict(center=sum(a),mean=sum(a*np.sin(l)/l),surface=sum(a*np.cos(l)))
 actual=stats(N);ref=stats(128)
 for k in actual:
  for a,z in [(actual[k],r[k]),(ref[k],r['reference'][k])]:
   err=abs(a-z);maxerr=max(maxerr,err);assert err<1e-12
 assert abs(r['lumped']-math.exp(-Bi*Fo))<1e-14
 assert abs(r['centerError']-(r['lumped']-ref['center']))<1e-12 and abs(r['meanError']-(r['lumped']-ref['mean']))<1e-12
 assert abs(r['maxDiff']-max(abs(r[k]-r['reference'][k]) for k in actual))<1e-14
 # analytic envelope based on λ_k≥kπ, coefficient bound, discrete geometric majorant
 x=N*math.pi;tail=4*math.exp(-x*x*Fo)/((2*x-1)*(-math.expm1(-math.pi**2*Fo*(2*N+1))))
 assert math.isclose(r['tail'],tail,rel_tol=1e-13,abs_tol=1e-300) and r['converged']==(tail<=1e-10)
 assert np.sum(abs(amp[N:]))<=tail+1e-300
 assert float(c['Bi'])==Bi and int(c['N'])==N and float(c['tail'])==r['tail']
print('PASS all140 slab cooling cases, continuous root brentq, independent modal center/mean/surface and analytic tail bound max delta',maxerr)
