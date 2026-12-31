import pathlib,sys,json,subprocess,math,random,csv,collections,mpmath as mp,numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2]);mp.mp.dps=80
def states(q):
 Q=mp.mpf(q);ret=[]
 # Independent solve in tail wave number via arctan and exact boundary phase:
 # z + arctan(z/k) = nπ/2, k=q*sin(alpha), evaluate alpha using high precision interval
 for n in range(1,9):
  d=Q-(n-1)*mp.pi/2
  if d<=mp.mpf('1e-13'):break
  l=mp.mpf(0);h=mp.pi/2
  for j in range(210):
   a=(l+h)/2;f=a+Q-Q*mp.cos(a)
   if f<d:l=a
   else:h=a
  a=(h+l)/2;k=Q*mp.sin(a);z=Q*mp.cos(a);ret.append((float(z),float(k),float(-k*k),n%2==1))
 return ret
def fd(q,L,m):
 # Independent centered grid physical stencil with off-diagonal -1/h²; use index selection rather than author value range
 N=2*L*m;h=1/m;V=np.r_[np.zeros((L-1)*m),np.full(2*m,-q*q),np.zeros((L-1)*m)]
 d=2*m*m+V;sub=np.full(N-1,-m*m,dtype=float)
 ev=eigvalsh_tridiagonal(d,sub,select='i',select_range=(0,min(N-1,8)))
 return ev[ev<-1e-12]
records=list(csv.DictReader((p/'evidence/reference.csv').open()));cache={};roots={}
for r in records:
 q=float(r['q']);L=int(r['half_box']);m=int(r['cells_per_unit']);i=int(r['state'])-1;k=(q,L,m)
 if q not in roots:roots[q]=states(q)
 if k not in cache:cache[k]=fd(q,L,m)
 v=cache[k];assert len(v)==int(r['fd_count']) and abs(roots[q][i][2]-float(r['root_E']))<1e-10
 if r['fd_E']:assert abs(v[i]-float(r['fd_E']))<1e-8,(r,v)
 else:assert len(v)<=i
print('archive',len(records),'rows,',len(cache),'independent finite-difference spectra PASS',flush=True)
rng=random.Random(849);qs=[.2,.201,1.58,8]+[rng.uniform(.2,8)for _ in range(52)]
for j in range(1,6):
 t=j*math.pi/2
 for d in [-1e-7,-1e-10,0,1e-12,1e-10,1e-8,1e-6]:
  if .2<t+d<8:qs.append(t+d)
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(q=>m.solve({{q}}))))'],input=json.dumps(qs).encode()))
for q,r in zip(qs,v):
 t=states(q);assert len(t)==len(r['states']) and r['values'][0]==len(t),(q,t,r['states'])
 for s,(z,k,e,even) in zip(r['states'],t):
  assert s['even']==even and s['E']<0 and s['k']>0
  assert abs(s['z']-z)<1e-12 and math.isclose(s['k'],k,rel_tol=1e-3,abs_tol=1e-15) and math.isclose(s['E'],e,rel_tol=2e-3,abs_tol=1e-24),(q,s,z,k,e)
 for ss,vals in zip([t[0],t[-1]],r['series']):
  z,k,e,ev=ss
  for i in [0,30,60,80,100,140,160]:
   x=-4+8*i/160
   if abs(x)<=1:pred=math.cos(z*x) if ev else math.sin(z*x)
   else:pred=(math.cos(z) if ev else math.copysign(math.sin(z),x))*math.exp(-k*(abs(x)-1))
   # odd sin(z) can be negative for higher odd states; avoid copysign abs
   if abs(x)>1 and not ev:pred=math.sin(z)*math.copysign(1,x)*math.exp(-k*(abs(x)-1))
   assert abs(vals[i]-pred)<1e-10
# Independent extra finite box discretization convergence at off-grid well depths
for q in [.47,2.37,4.81,7.17]:
 t=states(q);a=fd(q,48,32);b=fd(q,48,64)
 assert len(a)==len(b)==len(t),(q,a,b,t)
 assert abs(b[0]-t[0][2])<abs(a[0]-t[0][2]) and abs(b[0]-t[0][2])<.02
print('fresh',len(qs),'80-digit spectra incl near-threshold and 4 off-grid FD convergence PASS',flush=True)
def exercise(page,w):
 for q in [.271,1.5707963268948965,2.37,7.17]:
  page.fill('#q',str(q));page.click('#solve');a=page.locator('#metrics b').all_inner_texts();t=states(q);expect=[len(t),t[0][2],t[-1][2],t[0][1]]
  for x,e in zip(a,expect):assert math.isclose(float(x),e,rel_tol=.003,abs_tol=1e-22),(q,a,expect)
  assert page.locator('#graph polyline').count()==2
 page.fill('#q','99');page.click('#solve');assert page.locator('#metrics b').count()==0
 page.click('#reset');assert page.locator('#metrics b').count()==4
 return '4 new live well depths incl near-threshold 1e−10, invalid/reset'
if '--oracle-only' not in sys.argv:browsers(p,exercise)
