import itertools,random,json,subprocess,sys,hashlib
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def win(b,side):
 pts=[divmod(i,5) for i,x in enumerate(b) if x==side]
 for group in itertools.combinations(pts,4):
  rs,cs=zip(*group)
  if len(set(rs))==1 and max(cs)-min(cs)==3:return True
  if len(set(cs))==1 and max(rs)-min(rs)==3:return True
  if len(set(rs))==4 and max(rs)-min(rs)==3 and len(set(cs))==4 and max(cs)-min(cs)==3 and (len({r-c for r,c in group})==1 or len({r+c for r,c in group})==1):return True
  if len(set(rs))==2 and max(rs)-min(rs)==1 and len(set(cs))==2 and max(cs)-min(cs)==1:return True
 return False
wins=[]
for comb in itertools.combinations(range(25),4):
 b=[int(i in comb) for i in range(25)]
 if win(b,1):wins.append(comb)
js=lambda code,arg:json.loads(subprocess.check_output(['node','-e',code,str((p/'core.js').resolve()),json.dumps(arg)]))
actual=js("const m=require(process.argv[1]);console.log(JSON.stringify(m.pattern));",[])
assert {tuple(sorted(a)) for a in actual}==set(wins) and len(actual)==44
rng=random.Random(710); cases=[]
for _ in range(120):
 b=[0]*25;n=rng.choice([0,2,4,6,8,10,12]);idx=rng.sample(range(25),min(n,8));turn=rng.choice([1,2])
 for k,i in enumerate(idx):b[i]=k%2+1
 for j in range(5):
  src=rng.choice([None]+list(range(25)));dst=rng.randrange(25)
  cases.append([dict(b=b,turn=turn,winner=0,ply=n,draw=False),src,dst])
results=js("const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(args=>[m.legal(...args),m.step(...args)])))",cases)
for (s,f,t),(legal,next_s) in zip(cases,results):
 b=s['b'];side=s['turn']; ok=not b[t] and ((s['ply']<8 and f is None) or (s['ply']>=8 and f is not None and b[f]==side and 0<max(abs(f//5-t//5),abs(f%5-t%5))<=1))
 assert legal==ok
 if ok:
  nxt=b.copy()
  if f is not None:nxt[f]=0
  nxt[t]=side
  assert next_s==dict(b=nxt,turn=3-side,winner=side if win(nxt,side) else 0,ply=s['ply']+1,draw=False)
 else: assert next_s is None
print('44 independent exhaustive patterns,',len(cases),'move/turn/terminal cases')
