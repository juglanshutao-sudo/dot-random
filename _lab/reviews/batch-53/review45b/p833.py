import sys,pathlib,subprocess,json,math,random,mpmath as mp
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2]);mp.mp.dps=90
def oracle(e,u):
 e=mp.mpf(str(e));u=mp.mpf(str(u));tc=mp.asin(e);theta=tc+(mp.pi/2-tc)*u
 if u==0:return [0.,0.,0.,None]
 c=mp.cos(theta);g=mp.sqrt(mp.sin(theta)**2-e**2)
 if u==1:c=mp.mpf(0)
 r_s=(c-1j*g)/(c+1j*g);r_p=(e**2*c-1j*g)/(e**2*c+1j*g)
 ps=mp.arg(r_s);pp=mp.arg(r_p)
 if u==1:ps=pp=-mp.pi
 return [float(ps*180/mp.pi),float(pp*180/mp.pi),float((pp-ps)*180/mp.pi),float(1/g)]
import csv
records=list(csv.DictReader((p/'evidence/reference.csv').open()))
for r in records:
 e,u=float(r['eta']),float(r['u']);a=oracle(e,u)
 assert abs(a[0]-float(r['JS_TE']))<1e-10 and abs(a[1]-float(r['JS_TM']))<1e-10
print('archive reference.csv',len(records),'PASS',flush=True)
rng=random.Random(833)
cases=[[e,u] for e in [.5,.5001,.67,.813,.9499,.95] for u in [0,1e-300,1e-180,1e-100,1e-30,1e-15,1e-7,.001,.23,.7,.9999999999,1]]
# mp precision increase enough to separate sin^2 at smallest u
mp.mp.dps=380
cases += [[rng.uniform(.5,.95),rng.random()] for _ in range(61)]
v=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(([eta,u])=>m.solve({{eta,u}}))))'],input=json.dumps(cases).encode()))
for (e,u),r in zip(cases,v):
 t=oracle(e,u)
 for a,b in zip(r['values'],t):
  if b is None:assert a is None
  elif abs(b)<1e-8:assert abs(a-b)<max(1e-12,abs(b)*1e-10),((e,u),a,b)
  else:assert math.isclose(a,b,rel_tol=5e-8,abs_tol=1e-10),((e,u),a,b)
 assert r['rows'][2][1]<1e-14
 for i in [0,1,31,89,100]:
  expect=oracle(e,i/100)
  for j in range(2):assert abs(r['series'][j][i]-expect[j])<1e-10
print('independent high precision complex boundary coefficients',len(cases),'cases + 5 series positions each PASS',flush=True)
def exercise(page,w):
 def go(e,u):
  for k,x in [('eta',e),('u',u)]:page.fill('#'+k,str(x))
  page.click('#solve');a=page.locator('#metrics b').all_inner_texts();t=oracle(e,u)
  for x,y in zip(a,t):
   if y is None:assert x=='∞（临界）'
   elif abs(y)<1e-8:assert abs(float(x)-y)<1e-10
   else:assert math.isclose(float(x),y,rel_tol=7e-5,abs_tol=1e-7),(a,t)
 for e,u in [(.823,0),(.823,.37),(.823,1),(.901,1e-7),(.5,.5)]:go(e,u)
 page.fill('#eta','0.3');page.click('#solve');assert page.locator('#metrics b').count()==0
 page.click('#reset');assert page.locator('#metrics b').count()==4
 return 'five new live points, critical/grazing, invalid/reset'
if "--oracle-only" not in sys.argv:browsers(p,exercise)
