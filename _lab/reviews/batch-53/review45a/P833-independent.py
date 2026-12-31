from pathlib import Path
import sys,hashlib,json,subprocess,random,math
import mpmath as mp
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
mp.mp.dps=75
def truth(q):
 eta=mp.mpf(str(q['eta']));u=mp.mpf(str(q['u']));tc=mp.asin(eta);theta=tc+(mp.pi/2-tc)*u
 if not u:g=0;c=mp.cos(tc)
 elif u==1:g=mp.sqrt(1-eta**2);c=0
 else:g=mp.sqrt(mp.sin(theta)**2-eta**2);c=mp.cos(theta)
 # solve boundary continuity via tangential derivative; reflected basis has same tangential field coefficient.
 phase=[]
 for A in [c,eta**2*c]:
  R=(A-1j*g)/(A+1j*g);assert abs(abs(R)-1)<mp.mpf('1e-65')
  phase.append(float(mp.arg(R)*180/mp.pi) if u!=1 else -180.)
 return [*phase,phase[1]-phase[0],None if g==0 else float(1/g)]
def compare(q,d):
 e=truth(q)
 for a,b in zip(d['values'],e):
  if b is None:assert a is None
  else:assert math.isclose(a,b,rel_tol=2e-11,abs_tol=1e-10),(q,a,b)
 assert d['rows'][2][1]<1e-11
 for i,v in enumerate(zip(*d['series'])):
  ex=truth({'eta':q['eta'],'u':i/100})
  assert all(abs(x-y)<1e-9 for x,y in zip(v,ex[:2]))
r=random.Random(703);cases=[dict(eta=e,u=u) for e in [.5,.500001,.637,.875,.949999,.95] for u in [0,1e-15,1e-9,1e-5,.0007,.053,.23,.999999,1]]+[dict(eta=r.uniform(.5,.95),u=r.random()) for _ in range(30)]
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))"
D=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cases)]))
for q,d in zip(cases,D):compare(q,d)
print('84 fresh TIR parameter cases, high-precision direct sine-square + complex boundary coefficient (101 chart points each), including 1e-15 near critical')
# show near approximation failure beyond near-critical region
for q,d in zip(cases,D):
 if q['u']==1:
  assert abs(d['rows'][4][1]-d['values'][1])>1
print('far-from-critical approximation counterexamples and grazing phase limit')
import csv
rows=list(csv.DictReader(open(p/'evidence/reference.csv')))
for z in rows:
 q=dict(eta=float(z['eta']),u=float(z['u']));v=truth(q)
 assert abs(v[0]-float(z['mp_TE_phase']))<1e-9 and abs(v[1]-float(z['mp_TM_phase']))<1e-9
 assert abs(v[0]-float(z['JS_TE']))<1e-9 and abs(v[1]-float(z['JS_TM']))<1e-9
print(len(rows),'archived high-precision reference rows independently recomputed')
