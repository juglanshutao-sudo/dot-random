import sys,hashlib,json,subprocess,random,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=runpy.run_path(str(Path(__file__).with_name('yinsh-oracle.py')));dest=L['destinations'];rows=L['five_rows']
def call(code,arg):return json.loads(subprocess.check_output(['node','-e',code,str((p/'core.js').resolve()),json.dumps(arg)]))
C,I=call("const m=require(process.argv[1]);console.log(JSON.stringify([m.coords,m.initial()]))",[]);C=list(map(tuple,C));idx={q:i for i,q in enumerate(C)}
assert len(C)==85 and len(set(C))==85
assert set(C)=={(q,r) for q in range(-5,6) for r in range(-5,6) if max(abs(q),abs(r),abs(q+r))<=5 and (q,r) not in [(5,0),(0,5),(-5,5),(-5,0),(0,-5),(5,-5)]}
rng=random.Random(806);cases=[]
for i in range(110):
 b=[None]*85;pts=rng.sample(range(85),rng.randrange(10,65))
 for j in pts:b[j]=('marker' if rng.random()<.7 else 'ring',rng.choice([1,2]))
 s=dict(I);s.update(rings=[v[1] if v and v[0]=='ring' else 0 for v in b],markers=[v[1] if v and v[0]=='marker' else 0 for v in b],turn=1+i%2,nextTurn=1+i%2,phase='move',pool=51-sum(v is not None and v[0]=='marker' for v in b))
 m=dict(zip(C,b))
 if s['pool']<=0:continue
 cases.append((s,m))
code="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(s=>[Array.from({length:85},(_,i)=>m.legalDest(s,i)),[m.rows(s,1),m.rows(s,2)]])))"
N=0;moveCases=[]
for start in range(0,len(cases),20):
 cs=cases[start:start+20];out=call(code,[s for s,m in cs])
 for (s,m),(actual,R) in zip(cs,out):
  for i,p0 in enumerate(C):
   expected=dest(m,p0) if m[p0]==('ring',s['turn']) else {}
   assert set(actual[i])=={idx[q] for q in expected};N+=1
   if expected and rng.random()<.2:
    j=rng.choice(list(expected));moveCases.append([s,i,idx[j],expected[j]])
  for t,r in enumerate(R,1):assert {frozenset(C[i] for i in row) for row in r}==rows(m,t)
# Compare actual moves to independent ring/marker changes and row priority.
for j in range(0,len(moveCases),40):
 cs=moveCases[j:j+40];out=call("const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([s,i,j])=>m.move(s,i,j))))",[x[:3] for x in cs])
 for (s,i,j,passed),z in zip(cs,out):
  r=s['rings'].copy();m=s['markers'].copy();r[i]=0;r[j]=s['turn'];m[i]=s['turn']
  for q in passed:m[idx[tuple(q)]]=3-m[idx[tuple(q)]]
  assert z['rings']==r and z['markers']==m and z['pool']==s['pool']-1
  b=dict(zip(C,[('ring',r[k]) if r[k] else ('marker',m[k]) if m[k] else None for k in range(85)]))
  t=s['turn'];r1=rows(b,t);r2=rows(b,3-t)
  if r1:assert z['phase']=='row' and z['turn']==t
  elif r2:assert z['phase']=='row' and z['turn']==3-t
  elif z['pool']>0:assert z['phase']=='move' and z['turn']==3-t
print(len(cases),'fresh boards;',N,'ring/destination probes; all two-player five-window sets and',len(moveCases),'marker flip/turn/row transitions checked independently')
extra=call("""const m=require(process.argv[1]);let s=m.initial();s.phase='move';s.placed=[5,5];s.nextTurn=2;s.rings[m.index(0,-3)]=1;s.rings[m.index(0,3)]=2;for(let q=-2;q<=2;q++){s.markers[m.index(q,0)]=1;s.markers[m.index(q,1)]=2}s.pool=41;let a=m.resolve(s,1);let b=m.takeRow(a,m.rows(a,1)[0]);let c=m.takeRing(b,m.index(0,-3));let d=m.takeRow(c,m.rows(c,2)[0]);let e=m.takeRing(d,m.index(0,3));let f={...e,pool:0,score:[2,1]};let g=m.resolve(f,2);let h=m.resolve({...f,score:[1,1]},2);console.log(JSON.stringify([a,b,c,d,e,g,h]));""",[])
assert [(x['phase'],x['turn'],x['pool'],x['score']) for x in extra[:5]]==[('row',1,41,[0,0]),('ring',1,46,[0,0]),('row',2,46,[1,0]),('ring',2,51,[1,0]),('move',2,51,[1,1])]
assert extra[5]['winner']==1 and extra[5]['phase']=='end' and extra[6]['draw']
print('explicit simultaneous rows, active-priority/opponent resolution, ring removal, returned pool and exhaustion winner/draw verified')
