import sys,hashlib,json,subprocess,random,itertools,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=runpy.run_path(str(Path(__file__).with_name('game-oracles.py')));term=L['yavalath_terminal']
def node(code,arg):return json.loads(subprocess.check_output(['node','-e',code,str((p/'core.js').resolve()),json.dumps(arg)]))
coords=[tuple(c) for c in node("const m=require(process.argv[1]);console.log(JSON.stringify(m.coords))",[])];assert len(coords)==len(set(coords))==61 and set(coords)=={(q,r) for q in range(-4,5) for r in range(-4,5) if abs(q+r)<=4}
rng=random.Random(742);cases=[]
for _ in range(1500):
 b=[rng.choice([0,0,1,2]) for _ in coords];i=rng.randrange(61);side=rng.choice([1,2]);b[i]=side;cases.append([b,i,side])
# explicit simultaneous horiz 4 and vertical 3
b=[0]*61
for c in [(-2,0),(-1,0),(1,0),(0,-1),(0,1),(0,0)]:b[coords.index(c)]=1
cases.append([b,coords.index((0,0)),1])
for start in range(0,len(cases),100):
 cs=cases[start:start+100];out=node("const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(a=>m.result(...a))))",cs)
 for (b,i,s),o in zip(cs,out):
  w=term(dict(zip(coords,b)),coords[i]);assert w==o['winner']
  if w==s:assert o['end']=='win' and len(o['line'])>=4
  elif w==3-s:assert o['end']=='loss' and len(o['line'])==3
  else:assert o['end']==('draw' if all(b) else None)
  assert all(b[j]==s for j in o['line'])
print(len(cases),'fresh random and simultaneous line cases via axial direction scan, 61 coordinate check.')
