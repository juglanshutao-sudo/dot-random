import sys,pathlib,json,subprocess,math,numpy as np,csv
from scipy.integrate import simpson
from scipy.special import fresnel
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2])
def calc(u,n):
 a=np.linspace(0,u,n+1);cs=np.exp(1j*np.pi*a*a/2);z=complex(simpson(cs.real,x=a),simpson(cs.imag,x=a))
 b=(np.arange(n)+.5)*u/n;mid=np.sum(np.exp(1j*np.pi*b*b/2))*u/n
 I=lambda z:abs(z+(.5+.5j))**2/2
 return z,I(z),I(mid)
cases=[dict(u=u,n=n) for u in [-6,-5.1,-2.37,-.83,0,.27,1.13,3.41,6] for n in [16,38,126,256,1024]]
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(m.solve)))'],input=json.dumps(cases).encode()))
for c,r in zip(cases,v):
 u,n=c.values();z,s,m=calc(u,n)
 assert np.allclose([r['rows'][0][1],r['rows'][1][1]],[z.real,z.imag],atol=1e-12)
 assert np.allclose(r['values'][:2],[s,m],atol=1e-12)
 assert abs(r['rows'][2][1]-calc(u,n*2)[1])<1e-11
 if n==1024:
  S,C=fresnel(u);exact=((.5+C)**2+(.5+S)**2)/2
  assert abs(s-exact)<1e-7,(u,s,exact)
arch=list(csv.DictReader((p/'evidence/reference.csv').open()))
for row in arch:
 u,n=float(row['u']),int(row['N']);S,C=fresnel(u);I=((.5+C)**2+(.5+S)**2)/2;z,s,m=calc(u,n)
 assert np.allclose([float(row['scipy_C']),float(row['scipy_S']),float(row['scipy_I']),float(row['simpson_I']),float(row['midpoint_I'])],[C,S,I,s,m],atol=1e-11)
print('archive',len(arch),'validated',flush=True)
print('45 independent quadrature cases including SciPy special Fresnel limit PASS',flush=True)
def exercise(page,w):
 page.fill('#u','-2.37');page.fill('#n','126');page.click('#solve');a=[x for x in page.locator('#metrics b').all_text_contents()]
 assert abs(float(a[0])-calc(-2.37,126)[1])<1e-6 and float(a[2])==0,a
 page.fill('#u','0');page.click('#solve');assert float(page.locator('#metrics b').first.inner_text())==.25
 page.fill('#n','17');page.click('#solve');assert page.locator('#metrics b').count()==0
 return a
browsers(p,exercise)
