import pathlib,sys,json,subprocess,math,numpy as np,csv
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2])
def calc(s,t,L,n):
 dx=2*L/n;x=-L+np.arange(n)*dx;psi=np.exp(-x*x/(4*s*s));psi/=np.sqrt(dx*np.sum(psi**2));k=2*np.pi*np.fft.fftfreq(n,dx)
 rho=abs(np.fft.ifft(np.fft.fft(psi)*np.exp(-.5j*k*k*t)))**2
 st=s*math.sqrt(1+(t/(2*s*s))**2);ana=np.exp(-x*x/(2*st*st))/(math.sqrt(2*math.pi)*st)
 mass=np.sum(rho)*dx;rms=math.sqrt(np.sum(rho*x*x)*dx/mass);err=np.sum(abs(rho-ana))*dx
 return rho,ana,[st,rms,mass,err]
cases=[dict(s=s,t=t,L=L,n=n) for s,t,L in [(.73,0,5.8),(.73,3.14,7.2),(1.31,5.9,5.8),(1.99,.83,15.8),(.51,6,5.01)] for n in [64,128,256,512]]
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(m.solve)))'],input=json.dumps(cases).encode()))
for c,r in zip(cases,v):
 rho,ana,ref=calc(*c.values());assert np.allclose(r['values'],ref,rtol=1e-10,atol=1e-12)
 assert np.allclose(r['density'],rho,rtol=1e-9,atol=1e-12)
 assert np.allclose(r['series'][0],np.r_[ana,ana[0]],rtol=1e-10,atol=1e-12)
arch=list(csv.DictReader((p/'evidence/reference.csv').open()))
for row in arch:
 s,t,L,n=float(row['sigma']),float(row['time']),float(row['L']),int(row['N'])
 rho,ana,ref=calc(s,t,L,n)
 assert np.allclose([float(row['analytic_sigma']),float(row['periodic_rms']),float(row['analytic_L1_sample'])],[ref[0],ref[1],ref[3]],atol=1e-10)
print('archive',len(arch),'validated',flush=True)
print('20 fresh independent NumPy FFT and analytical Gaussian density cases PASS',flush=True)
def exercise(page,w):
 for k,v in dict(s='.73',t='3.14',L='7.2',n='128').items():
  loc=page.locator('#'+k)
  if loc.evaluate("el=>el.tagName")=='SELECT':loc.select_option(value=v)
  else:loc.fill(v)
 page.click('#solve');a=[float(v) for v in page.locator('#metrics b').all_text_contents()]
 assert np.allclose(a,calc(.73,3.14,7.2,128)[2],rtol=1e-5,atol=1e-6),a
 page.fill('#s','.49');page.click('#solve');assert page.locator('#metrics b').count()==0
 return a
browsers(p,exercise)
