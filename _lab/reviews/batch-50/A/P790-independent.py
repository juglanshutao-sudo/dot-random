import sys,hashlib,json,subprocess,random,itertools,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=runpy.run_path(str(Path(__file__).with_name('game-oracles.py')));ref=L['abalone_step']
def call(code,arg):return json.loads(subprocess.check_output(['node','-e',code,str((p/'core.js').resolve()),json.dumps(arg)]))
C,D,I,T=call("const m=require(process.argv[1]);console.log(JSON.stringify([m.coords,m.dirs,m.initial(),m.training()]))",[])
C=list(map(tuple,C));D=list(map(tuple,D));assert len(C)==61 and set(C)=={(q,r) for q in range(-4,5) for r in range(-4,5) if abs(q+r)<=4}
assert I['b'].count(1)==I['b'].count(2)==14 and T['b'].count(1)==14 and T['b'].count(2)==9
rng=random.Random(790);cases=[]
for trial in range(65):
 s=dict(b=[rng.randrange(3) for _ in C],turn=1+trial%2,captured=[rng.randrange(0,6),rng.randrange(0,6)],winner=0,ply=trial)
 active=[i for i,v in enumerate(s['b']) if v==s['turn']]
 groups=[]
 for i in active:
  groups.append([i]);q,r=C[i]
  for dq,dr in D[:3]:
   g=[i]
   for j in [1,2]:
    v=(q+j*dq,r+j*dr)
    if v in C and C.index(v) in active:g.append(C.index(v));groups.append(g.copy())
    else:break
 for g in groups:
  for d in range(6):cases.append([s,g,d])
 for _ in range(10):
  g=rng.sample(range(61),rng.randrange(1,4));cases.append([s,g,rng.randrange(6)])
cases.append([T,[C.index((i,0)) for i in range(3)],0])
legal=cap=0
for i in range(0,len(cases),100):
 cs=cases[i:i+100];out=call("const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(v=>m.step(...v))))",cs)
 for (s,g,d),z in zip(cs,out):
  a=ref(dict(zip(C,s['b'])),[C[j] for j in g],D[d],s['turn'])
  if a is None:assert z is None
  else:
   b,c=a;caps=s['captured'].copy();caps[s['turn']-1]+=c;expected=dict(b=[b[k] for k in C],turn=3-s['turn'],captured=caps,winner=s['turn'] if caps[s['turn']-1]>=6 else 0,ply=s['ply']+1)
   assert z==expected,(s,g,d,z,expected);legal+=1;cap+=c
print(len(cases),'fresh legal/illegal move candidates,',legal,'legal and',cap,'ejections; geometry, initial counts, sixth capture independently verified')
