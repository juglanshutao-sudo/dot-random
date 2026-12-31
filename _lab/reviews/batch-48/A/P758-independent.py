import sys,hashlib,json,subprocess,random,itertools,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=runpy.run_path(str(Path(__file__).with_name('game-oracles.py')));win=L['conn4'];drop=L['c4_drop'];rng=random.Random(758)
R,C=6,7
def simulate(seq):
 b=[0]*42;t=1;states=[]
 for ply,c in enumerate(seq,1):
  d=drop(b,R,C,t,c)
  if d is None:raise AssertionError('invalid fixture')
  b,i=d;w=t if win(b,R,C,t) else 0;draw=not w and all(b)
  states.append(dict(b=b,turn=3-t,winner=w,draw=draw,ply=ply,last=i))
  t=3-t
  if w or draw:assert ply==len(seq);break
 return states
fixtures=json.loads((p/'fixtures.json').read_text())
seqs=list(fixtures.values())
for _ in range(180):
 b=[0]*42;seq=[];t=1
 while True:
  legal=[k for k in range(C) if b[k]==0]
  c=rng.choice(legal);seq.append(c);b,i=drop(b,R,C,t,c)
  if win(b,R,C,t) or all(b):break
  t=3-t
 seqs.append(seq)
code="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(a=>{let s=m.initial();return a.map(c=>s=m.step(s,c))})))"
N=0
for start in range(0,len(seqs),15):
 cs=seqs[start:start+15];out=json.loads(subprocess.check_output(['node','-e',code,str((p/'core.js').resolve()),json.dumps(cs)]))
 for seq,states in zip(cs,out):
  expected=simulate(seq);assert len(states)==len(expected)
  for a,b in zip(states,expected):
   l=a.pop('line');assert a==b
   if a['winner']:assert len(l)>=4 and all(a['b'][k]==a['winner'] for k in l)
   else:assert not l
   N+=1
assert simulate(fixtures['draw'])[-1]['draw']
print(len(seqs),'complete game sequences and',N,'state transitions, every gravity and global line outcome independent; all stored directional and draw fixtures')
