import pathlib,sys,json,subprocess,math,numpy as np,csv
from scipy.interpolate import RegularGridInterpolator
from common import freeze,browsers
from fd48 import laplace_dirichlet
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2])
cases=[dict(h=h,m=m,n=n,x=x,y=y) for h,m in [(.63,1),(1.43,2),(1.87,3)] for n in [8,19,53,80] for x,y in [(0,.3),(.29,.63),(.77,.81),(.26,1)]]
vals=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(m.solve)))'],input=json.dumps(cases).encode()))
cache={}
def calc(h,m,n,x,y):
 if (h,m,n) not in cache:
  t=np.linspace(0,1,n+1);U=np.zeros((n+1,n+1));U[-1,:]=np.sin(m*math.pi*t);U[-1,0]=U[-1,-1]=0
  F=laplace_dirichlet(U,1/n,h/n);E=np.outer(np.sinh(m*math.pi*h*t)/math.sinh(m*math.pi*h),np.sin(m*math.pi*t))
  cache[h,m,n]=(RegularGridInterpolator((t,t),F),float(np.max(abs(F-E))))
 interp,err=cache[h,m,n];exact=math.sin(m*math.pi*x)*math.sinh(m*math.pi*h*y)/math.sinh(m*math.pi*h);num=float(interp((y,x)))
 return exact,num,err,interp
for c,r in zip(cases,vals):
 h,m,n,x,y=c.values();a,b,e,interp=calc(*c.values())
 assert np.allclose(r['values'],[a,b,abs(a-b),e],atol=1e-11,rtol=1e-9),(c,r)
 t=np.linspace(0,1,81);assert np.allclose(r['series'][1],interp(np.column_stack([t,np.zeros(81)+x])),atol=1e-11)
 assert r['rows'][0][1]<1e-7
arch=list(csv.DictReader((p/'evidence/reference.csv').open()))
for row in arch:
 h,m,n,x,y=float(row['H']),int(row['m']),int(row['N']),float(row['x']),float(row['y'])
 a,b,e,_=calc(h,m,n,x,y)
 assert abs(float(row['scipy_sparse_bilinear'])-b)<1e-10
 assert abs(float(row['node_max_error'])-e)<1e-10
 assert abs(float(row['selected_error'])-abs(a-b))<1e-10
print('archive',len(arch),'validated',flush=True)
print('48 independent sparse FD cases PASS',flush=True)
def exercise(page,w):
 for k,v in dict(h='1.43',m='2',n='19',x='.29',y='.63').items():page.fill('#'+k,v)
 page.click('#solve');a=[float(v) for v in page.locator('#metrics b').all_text_contents()]
 x,b,e,_=calc(1.43,2,19,.29,.63);assert abs(a[0]-x)<1e-6 and abs(a[1]-b)<1e-6
 page.fill('#n','7');page.click('#solve');assert page.locator('#metrics b').count()==0
 return a
browsers(p,exercise)
