import pathlib,sys,json,subprocess,csv,math,cmath,random,numpy as np
from scipy.fft import fft,ifft,fftfreq
from scipy.integrate import quad
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2])
def grid(z,L,N):
 dx=2*L/N;x=-L+dx*np.arange(N);f0=np.exp(-x*x);k=2*np.pi*fftfreq(N,dx)
 u1=ifft(fft(f0)*np.exp(-1j*z*k*k/4))
 u=u1[:,None]*u1[None,:];r2=x[:,None]**2+x[None,:]**2;ex=np.exp(-r2/(1+1j*z))/(1+1j*z)
 power=(np.sum(abs(u1)**2)*dx)**2;init=(np.sum(f0*f0)*dx)**2;phase=np.angle(u1[N//2]**2)
 return np.max(abs(u[r2<=4]-ex[r2<=4])),power,init,phase
rows=list(csv.DictReader((p/'evidence/reference.csv').open()))
for r in rows:
 z,L,N=float(r['z']),int(r['half_box']),int(r['N']);e,P,I,a=grid(z,L,N)
 for x,k in [(e,'central_max_complex_abs_error'),(P,'power'),(I,'initial_power'),(a,'center_phase')]:assert abs(x-float(r[k]))<1e-12,(r,k,x)
print('all',len(rows),'2D archive spectra reproduced independently via separable 1D FFT',flush=True)
rng=random.Random(865);cases=[[z,r]for z in [-5,-4.7,-1.3,-.47,0,.23,1.67,4.91,5]for r in [0,.2,1.3,4]]+[[rng.uniform(-5,5),rng.uniform(0,4)]for _ in range(65)]
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(([z,r])=>m.solve({{z,r}}))))'],input=json.dumps(cases).encode()))
def expected(z,r):
 b=1+1j*z;u=cmath.exp(-r*r/b)/b
 return [abs(b),abs(1/b)**2,(-1/b).imag,cmath.phase(1/b)*180/math.pi],abs(u)**2,(-cmath.phase(b)+z*r*r/(1+z*z))
for (z,r),d in zip(cases,v):
 vals,I,phase=expected(z,r)
 for a,b in zip(d['values'],vals):assert abs(a-b)<1e-12
 assert abs(d['rows'][0][1]-I)<1e-12 and abs(d['rows'][1][1]-phase)<1e-12
 for j in [0,11,50,78,100]:
  x=8*j/100-4;_,I,phase=expected(z,x)
  assert abs(d['series'][0][j]-I)<1e-12 and abs(d['phaseSeries'][j]-phase)<1e-12
# Fresh independent direct Fresnel convolution quadrature (no FFT) on 20 non-grid coordinates
def prop(z,x):
 f=lambda t:cmath.exp(-t*t+1j*(x-t)**2/z)
 return (quad(lambda t:f(t).real,-9,9,epsabs=1e-11,limit=400)[0]+1j*quad(lambda t:f(t).imag,-9,9,epsabs=1e-11,limit=400)[0])/cmath.sqrt(1j*math.pi*z)
for z in [-4.9,-2.7,-.43,.67,3.73]:
 for x,y in [(0,0),(.13,.78),(1.57,2.11),(3.23,.45)]:
  u=prop(z,x)*prop(z,y);ex=cmath.exp(-(x*x+y*y)/(1+1j*z))/(1+1j*z);assert abs(u-ex)<2e-10
 e,P,I,phase=grid(z,20,257);assert e<1e-10 and abs(P-I)<1e-10
print('fresh',len(cases),'analytic complex model + 20 independent Fresnel quadratures +5 odd-grid FFT PASS',flush=True)
def exercise(page,w):
 for z,r in [(-3.17,1.43),(0,2.19),(.85,0),(4.91,3.1)]:
  page.fill('#z',str(z));page.fill('#r',str(r));page.click('#solve');a=page.locator('#metrics b').all_inner_texts();q,_,_=expected(z,r)
  assert len(a)==4
  for x,t in zip(a,q):assert math.isclose(float(x),t,rel_tol=2e-5,abs_tol=1e-8),(a,q)
  assert page.locator('#graph polyline').count()>0
 page.fill('#z','6');page.click('#solve');assert page.locator('#metrics b').count()==0
 page.click('#reset');assert page.locator('#metrics b').count()==4
 return '4 fresh live normalized beam cases incl negative z and waist, invalid/reset'
if '--oracle-only' not in sys.argv:browsers(p,exercise)
