import pathlib,sys,json,subprocess,math,numpy as np,csv
from scipy.optimize import root,brentq
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2])
def calc(b,n,x):
 U=1+b/2
 def exact(x):
  return brentq(lambda y:y+b*y*y/2-U*x,0,1,xtol=1e-14)
 def flux(T):
  T=np.r_[0,T,1];k=1+b*T
  return n*np.diff(T)*2/(1/k[:-1]+1/k[1:])
 f=lambda T:np.diff(flux(T))
 s=root(f,np.arange(1,n)/n,tol=1e-11);assert np.max(abs(f(s.x)))<1e-8
 T=np.r_[0,s.x,1];q=flux(s.x);grid=np.arange(n+1)/n;truth=np.array([exact(x) for x in grid]);val=float(np.interp(x,grid,T))
 return exact(x),val,U,float(q.mean()),T,float(np.max(abs(T-truth)))
cases=[dict(b=b,n=n,x=x) for b in [-.79,-.33,0,.87,2.91] for n,x in [(4,.21),(19,.37),(63,.89),(128,.51)]]
vals=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(m.solve)))'],input=json.dumps(cases).encode()))
for c,r in zip(cases,vals):
 a,b,U,q,T,err=calc(*c.values());assert np.allclose(r['values'],[a,b,U,q],atol=1e-10,rtol=1e-9)
 assert np.allclose(r['nodes'],T,atol=1e-10) and abs(r['rows'][0][1]-err)<1e-10
arch=list(csv.DictReader((p/'evidence/reference.csv').open()))
for row in arch:
 b,n,x=float(row['beta']),int(row['N']),float(row['x'])
 a,v,U,q,T,err=calc(b,n,x)
 assert abs(float(row['root_flux'])-q)<1e-9 and abs(float(row['max_node_error'])-err)<1e-9
print('archive',len(arch),'validated',flush=True)
print('20 fresh independent nonlinear face-flux root solve + Kirchhoff root PASS',flush=True)
def exercise(page,w):
 for k,v in dict(b='-.79',n='19',x='.37').items():page.fill('#'+k,v)
 page.click('#solve');a=[float(v) for v in page.locator('#metrics b').all_text_contents()]
 assert np.allclose(a,calc(-.79,19,.37)[:4],rtol=1e-5,atol=1e-6)
 page.fill('#b','-1');page.click('#solve');assert page.locator('#metrics b').count()==0
 return a
browsers(p,exercise)
