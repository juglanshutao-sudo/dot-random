from pathlib import Path
import mpmath as mp, json,math,collections,random,subprocess
mp.mp.dps=75
data=json.loads(Path('evidence/experiment.json').read_text());R=data['data'];assert len(R)==98==data['summary']['count']
states=collections.Counter();delta=0
def oracle(n1,n2,t,z):
 a,b,x=map(lambda v:mp.mpf(str(v)),(n1,n2,t));tr=x*mp.pi/180
 R0=((a-b)/(a+b))**2
 assert abs(float(R0)-z['R0'])<1e-14
 crit=mp.asin(b/a)*180/mp.pi if a>b else None;brew=mp.atan(b/a)*180/mp.pi if a!=b else None
 for f,v in [('critical',crit),('brew',brew)]:
  if v is None:assert z[f] is None
  else:assert abs(z[f]-float(v))<1e-12
 if a==b:state='同介质';T=tr;rs=rp=0;ts=tp=1
 elif crit is not None and abs(x-crit)<mp.mpf('3e-13') and z['state']=='临界':state='临界';T=mp.pi/2;rs=rp=1;ts=tp=0
 elif crit is not None and x>=crit:state='全反射';T=None;rs=rp=1;ts=tp=0
 else:
  state='透射';T=mp.asin(a/b*mp.sin(tr));c=mp.cos(tr);d=mp.cos(T)
  # Amplitude r and flux ratio T, independent derivation from boundary continuity
  es=2*a*c/(a*c+b*d);ep=2*a*c/(b*c+a*d)
  rs=((a*c-b*d)/(a*c+b*d))**2;rp=((b*c-a*d)/(b*c+a*d))**2
  ts=b*d/(a*c)*es**2;tp=b*d/(a*c)*ep**2
 assert z['state']==state,(n1,n2,t,z['state'],state)
 tol=2e-9 if crit is not None and abs(x-crit)<mp.mpf('1e-7') else 5e-12
 global delta
 for k,v in [('Rs',rs),('Rp',rp),('Ts',ts),('Tp',tp)]:
  d=abs(z[k]-float(v));delta=max(delta,d);assert d<tol,(n1,n2,t,k,d)
  assert 0<=z[k]<=1+1e-14
 if T is None:assert z['tt'] is None
 else:assert abs(z['tt']-float(T*180/mp.pi))<(1e-7 if tol>1e-10 else 1e-9)
 assert abs(z['Rs']+z['Ts']-1)<1e-13 and abs(z['Rp']+z['Tp']-1)<1e-13
 assert abs(z['errS']-abs(z['Rs']-z['R0']))<1e-14 and abs(z['errP']-abs(z['Rp']-z['R0']))<1e-14
 return state
for r in R:states[oracle(r['n1'],r['n2'],r['t'],r)]+=1
assert dict(states)==data['summary']['states'];assert max(r['errS'] for r in R)==data['summary']['errS'] and max(r['errP'] for r in R)==data['summary']['errP']
assert max(r['balance'] for r in R)==data['summary']['energyError']
rng=random.Random(449);cs=[]
for i in range(120):cs.append([rng.uniform(1,3),rng.uniform(1,3),rng.uniform(0,89.9)])
for a,b in [(3,1),(2.5,1.1),(1.5,1.3)]:
 c=math.degrees(math.asin(b/a))
 for d in [-1e-7,-1e-10,1e-10,1e-7]:cs.append([a,b,c+d])
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>m.solve(...a))))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs).encode()))
for (a,b,t),r in zip(cs,out):oracle(a,b,t,r)
print('PASS 98 archived samples and 132 new randomized/critical-angle cases, 75-digit Snell and independent amplitude/flux coefficients; max absolute coefficient difference',delta, 'archive states',dict(states))
