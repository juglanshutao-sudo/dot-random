import sys,hashlib,json,itertools,random,subprocess
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def moves(b,R,C,turn):
 return sorted([ [i,j] for i,v in enumerate(b) if v==turn for j,w in enumerate(b) if w==3-turn and abs(i//C-j//C)+abs(i%C-j%C)==1 ])
def transition(s,i,j):
 b=s['b'].copy();R,C,t=s['R'],s['C'],s['turn']
 if [i,j] not in moves(b,R,C,t) or s['winner']:return None
 b[i]=0;b[j]=t
 return dict(R=R,C=C,b=b,turn=3-t,ply=s['ply']+1,winner=0 if moves(b,R,C,3-t) else t)
states=[dict(R=2,C=3,b=list(b),turn=t,ply=0,winner=0) for b in itertools.product(range(3),repeat=6) for t in (1,2)]
rng=random.Random(726)
for R,C in [(4,4),(5,6)]:
 for _ in range(20):
  s=dict(R=R,C=C,b=[(r+c)%2+1 for r in range(R) for c in range(C)],turn=1,winner=0,ply=0)
  while True:
   states.append(s);m=moves(s['b'],R,C,s['turn'])
   if s['winner']:break
   s=transition(s,*rng.choice(m))
checks=0
for start in range(0,len(states),100):
 cs=states[start:start+100]
 js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(s=>{const z=m.moves(s);return [z,z.map(([i,j])=>m.step(s,i,j)),m.step(s,-1,0)]})))"
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cs)]))
 for s,(m,d,invalid) in zip(cs,out):
  exp=[] if s['winner'] else moves(s['b'],s['R'],s['C'],s['turn']);assert sorted(m)==exp and invalid is None
  for pair,a in zip(m,d):assert a==transition(s,*pair);checks+=1
print(len(states),'exhaustive small plus 40 seeded genuine game states;',checks,'legal transitions verified independently')
