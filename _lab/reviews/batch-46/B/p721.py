import pathlib,sys,subprocess,json,math,csv,numpy as np
from common import freeze,browsers
from numerical_oracles import harmonic_fd
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2])
cases=[dict(a=a,period=t,depth=d,n=n) for a,t in [(0.63,13.8),(8.89,3599),(1.03,241)] for d in [0,.3,1.13,2.89,4] for n in [16,37,99,320]]
vals=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(m.solve)))'],input=json.dumps(cases).encode()))
cache={}
for c,r in zip(cases,vals):
 a,t,d,n=c.values();delta=math.sqrt(a*t/math.pi)
 if n not in cache:cache[n]=harmonic_fd(n+1,8,1,math.pi)
 z=cache[n];grid=np.linspace(0,8,n+1)
 z0=np.interp(d,grid,z.real)+1j*np.interp(d,grid,z.imag);ph=np.angle(z0)+2*math.pi*round((-d-np.angle(z0))/(2*math.pi))
 assert np.allclose(r['values'],[delta,math.exp(-d),abs(z0),-d],rtol=1e-10,atol=1e-10)
 assert abs(r['rows'][1][1]-ph)<1e-10
 assert np.allclose(r['series'][1],np.abs(np.interp(np.arange(81)/20,grid,z.real)+1j*np.interp(np.arange(81)/20,grid,z.imag)),atol=1e-12)
arch=list(csv.DictReader((p/'evidence/reference.csv').open()))
for row in arch:
 d=float(row['depth_delta']);n=int(row['n'])
 if n not in cache:cache[n]=harmonic_fd(n+1,8,1,math.pi)
 z=cache[n];grid=np.linspace(0,8,n+1);x=np.interp(d,grid,z.real)+1j*np.interp(d,grid,z.imag)
 ph=np.angle(x)+2*math.pi*round((-d-np.angle(x))/(2*math.pi))
 assert abs(float(row['scipy_amp'])-abs(x))<1e-11
 assert abs(float(row['scipy_phase'])-ph)<1e-11
 assert abs(float(row['analytic_amp'])-math.exp(-d))<1e-11
print('archive',len(arch),'validated',flush=True)
print('dense independent complex FD' ,len(cases),'PASS',flush=True)
def exercise(page,w):
 for k,v in dict(a='0.63',period='13.8',depth='1.13',n='37').items():page.fill('#'+k,v)
 page.click('#solve');a=[float(v) for v in page.locator('#metrics b').all_text_contents()]
 assert abs(a[0]-math.sqrt(.63*13.8/math.pi))<1e-6 and abs(a[1]-math.exp(-1.13))<1e-6,a
 page.fill('#n','15');page.click('#solve');assert page.locator('#metrics b').count()==0
 return a
browsers(p,exercise)
