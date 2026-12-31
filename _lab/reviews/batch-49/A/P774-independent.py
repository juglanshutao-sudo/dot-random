import sys,hashlib,json,subprocess,random,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=runpy.run_path(str(Path(__file__).with_name('game-oracles.py')));moves=L['quixo_moves'];apply=L['quixo_apply'];lines=L['quixo_lines'];rng=random.Random(774)
fixtures=json.loads((p/'fixtures.json').read_text());cases=[]
def play(seq=None):
 b=[0]*25;t=1;ply=0;winner=0;actual=[]
 while not winner and ply<150:
  options=moves(b,5,t)
  if seq is not None:
   if ply>=len(seq):break
   i,j=seq[ply]
  else:i,j=rng.choice(options)
  assert (i,j) in options;new=apply(b,5,t,i,j);w=lines(new);winner=(3-t if 3-t in w else t if t in w else 0)
  cases.append([dict(b=b,turn=t,winner=0,line=[],ply=ply,end=None),i,j,options,new,winner])
  actual.append(dict(b=new,turn=3-t,winner=winner,line=[],ply=ply+1,end='opponent-line' if 3-t in w else 'own-line' if t in w else None))
  b=new;t=3-t;ply+=1
 if seq is not None:assert ply==len(seq) and winner
 return actual[-1],lines(b)
for key,seq in fixtures.items():
 final,w=play(seq);assert {'own':{3-final['turn']},'enemy':{final['turn']},'both':{1,2}}[key]==w
for _ in range(75):play()
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([s,i,j])=>[Array.from({length:25},(_,k)=>m.choices(s,k).sort((a,b)=>a-b)),m.step(s,i,j),m.step(s,12,0)])))"
for i in range(0,len(cases),75):
 cs=cases[i:i+75];inp=[x[:3] for x in cs]
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(inp)]))
 for (s,i,j,options,new,winner),(opts,d,invalid) in zip(cs,out):
  assert [(k,v) for k,a in enumerate(opts) for v in a]==options and invalid is None
  assert d['b']==new and d['winner']==winner and d['turn']==3-s['turn'] and d['ply']==s['ply']+1
  assert d['end']==('opponent-line' if winner==3-s['turn'] else 'own-line' if winner==s['turn'] else None)
print(len(cases),'valid game transitions and all perimeter options independently checked across 75 seeded games and stored own/enemy/both fixtures')
