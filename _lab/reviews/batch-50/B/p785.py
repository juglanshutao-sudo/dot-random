import pathlib,sys,json,subprocess,math,numpy as np,csv
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2])
def calc(sx,sy,a,t,L,n):
 dx=2*L/n;x=-L+np.arange(n)*dx;k=2*np.pi*np.fft.fftfreq(n,dx)
 initial=np.exp(-.5*((x[None,:]/sx)**2+(x[:,None]/sy)**2));initial/=initial.sum()*dx**2
 z=np.fft.ifft2(np.fft.fft2(initial)*np.exp(-a*t*(k[None,:]**2+k[:,None]**2)))
 wx,wy=math.sqrt(sx*sx+2*a*t),math.sqrt(sy*sy+2*a*t)
 ana=np.exp(-.5*((x[None,:]/wx)**2+(x[:,None]/wy)**2))/(2*math.pi*wx*wy)
 return z.real,ana,[wx,wy,z.real.sum()*dx*dx,np.sum(abs(z.real-ana))*dx*dx]
cases=[dict(sx=sx,sy=sy,a=a,t=t,L=L,n=n) for sx,sy,a,t,L in [(.63,1.41,.27,0,5.9),(1.73,.53,1.32,4.87,4.1),(.51,1.99,.11,.032,12),(1.31,1.68,.75,2.37,8.53)] for n in [32,64,128]]
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(m.solve)))'],input=json.dumps(cases).encode()))
for c,r in zip(cases,v):
 z,a,ref=calc(*c.values());assert np.allclose(r['values'],ref,rtol=1e-10,atol=1e-11);assert np.allclose(r['field'],z,atol=1e-11);assert np.allclose(r['analytic'],a,atol=1e-11)
arch=list(csv.DictReader((p/'evidence/reference.csv').open()))
for row in arch:
 args=[float(row[k]) for k in ['sx','sy','alpha','time','L']]+[int(row['N'])]
 z,a,ref=calc(*args)
 assert np.allclose([float(row['analytic_L1_sample']),float(row['total_heat'])],[ref[3],ref[2]],atol=1e-10)
print('archive',len(arch),'validated',flush=True)
print('12 fresh full-field independent NumPy 2D FFT and analytical diffusion PASS',flush=True)
def exercise(page,w):
 for k,v in dict(sx='1.31',sy='1.68',a='.75',t='2.37',L='8.53',n='64').items():
  loc=page.locator('#'+k)
  if loc.evaluate("el=>el.tagName")=='SELECT':loc.select_option(value=v)
  else:loc.fill(v)
 page.click('#solve');a=[float(v) for v in page.locator('#metrics b').all_text_contents()]
 assert np.allclose(a,calc(1.31,1.68,.75,2.37,8.53,64)[2],rtol=1e-5,atol=1e-6),a
 page.fill('#sx','.49');page.click('#solve');assert page.locator('#metrics b').count()==0
 return a
browsers(p,exercise)
