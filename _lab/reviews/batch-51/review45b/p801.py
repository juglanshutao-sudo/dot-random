import pathlib,sys,json,subprocess,math,numpy as np,csv
from scipy.integrate import quad,simpson,solve_ivp
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2])
def period(q,n):
 x=np.linspace(0,np.pi/2,n+1)
 return 4*simpson(1/np.sqrt(1+q*(1+np.sin(x)**2)/2),x=x)
def rk_exact(q):
 def f(t,y):return y[1],-y[0]-q*y[0]**3
 def event(t,y):return y[0]
 event.terminal=True;event.direction=-1
 sol=solve_ivp(f,(0,20),(1,0),events=event,rtol=1e-11,atol=1e-13,method='DOP853')
 return 4*sol.t_events[0][0]
cases=[dict(q=q,n=n,dt=dt) for q in [-.95,-.81,-.37,0,.39,1.63,3] for n,dt in [(16,.1),(62,.037),(256,.005)]]
vals=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(m.solve)))'],input=json.dumps(cases).encode()))
for c,r in zip(cases,vals):
 q,n,dt=c.values();s=period(q,n);exact=4*quad(lambda x:1/math.sqrt(1+q*(1+math.sin(x)**2)/2),0,math.pi/2,epsabs=1e-12)[0]
 ref=rk_exact(q);assert abs(exact-ref)<1e-9
 assert abs(s-r['values'][0])<1e-10 and abs(abs(period(q,n*2)-s)-r['rows'][0][1])<1e-10
 assert abs(r['values'][1]-exact)<.05,(c,r,exact)
 if dt<.006:assert abs(r['values'][1]-exact)<.0001
 assert abs(r['rows'][3][1]-(.5+q/4))<1e-12 and r['rows'][2][1]<.005
 print(q,n,dt,abs(r['values'][1]-exact))
arch=list(csv.DictReader((p/'evidence/reference.csv').open()))
from functools import lru_cache
ref_cached=lru_cache(None)(rk_exact)
for row in arch:
 q,N=float(row['q']),int(row['N']);s=period(q,N);ref=ref_cached(q)
 assert abs(float(row['scipy_event_period'])-ref)<1e-8 and abs(float(row['scipy_ellipk_period'])-ref)<1e-8
 assert abs(float(row['simpson'])-s)<1e-10
print('archive',len(arch),'validated',flush=True)
print('21 fresh Simpson and adaptive DOP853 event PASS',flush=True)
def exercise(page,w):
 for k,v in dict(q='-.81',n='62',dt='.037').items():page.fill('#'+k,v)
 page.click('#solve');a=[float(v) for v in page.locator('#metrics b').all_text_contents()]
 assert abs(a[0]-period(-.81,62))<1e-5 and abs(a[1]-rk_exact(-.81))<.05
 page.fill('#q','-1');page.click('#solve');assert page.locator('#metrics b').count()==0
 return a
browsers(p,exercise)
