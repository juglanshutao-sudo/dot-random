from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
import numpy as np
from scipy.sparse import diags,eye,kron
from scipy.sparse.linalg import spsolve
from scipy.interpolate import RegularGridInterpolator
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p753-rectangular-dirichlet-mode'
rng=random.Random(753);cases=[dict(h=rng.uniform(.5,2),m=rng.randint(1,3),n=rng.randint(8,80),x=rng.choice([0,1,rng.random()]),y=rng.choice([0,1,rng.random()])) for _ in range(92)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mx=0
for a,r in zip(cases,out):
 h,m,n,x,y=[a[k] for k in ['h','m','n','x','y']];k=m*np.pi;D=diags([1,-2,1],[-1,0,1],shape=(n-1,n-1),format='csr');I=eye(n-1,format='csr');A=kron(I,D)+kron(D,I)/(h*h);v=np.linspace(0,1,n+1);top=np.sin(k*v);top[0]=top[-1]=0;rhs=np.zeros((n-1,n-1));rhs[-1,:]=-top[1:-1]/h**2
 U=np.zeros((n+1,n+1));U[-1,:]=top;U[1:-1,1:-1]=spsolve(A.tocsr(),rhs.ravel()).reshape(n-1,n-1)
 exact=np.outer(np.sinh(k*h*v)/np.sinh(k*h),top);y0=math.sin(k*x)*math.sinh(k*h*y)/math.sinh(k*h);approx=float(RegularGridInterpolator((v,v),U)([y,x])[0]);ref=[y0,approx,abs(y0-approx),float(abs(exact-U).max())]
 for z,w in zip(ref,r['values']):assert abs(z-w)<1e-11;mx=max(mx,abs(z-w))
 series=RegularGridInterpolator((v,v),U)(np.column_stack([np.linspace(0,1,81),np.full(81,x)]));assert np.max(abs(series-r['series'][1]))<1e-11
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errors=[];remote=[];t.on('pageerror',lambda e:errors.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#m').fill('1');t.locator('#x').fill('0.5');t.locator('#y').fill('1');t.locator('#n').fill('32');assert not t.locator('#metrics b').count();t.locator('#solve').click();v=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert v[0]==v[1]==1 and v[2]<1e-10
  t.locator('#y').fill('0');t.locator('#solve').click();assert all(abs(float(z))<1e-12 for z in t.locator('#metrics b').all_inner_texts()[:3])
  t.locator('#n').fill('8.5');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()==4;assert not errors and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh independent sparse Kronecker 2D solves + bilinear interpolation; max absolute',mx,'dual real UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
