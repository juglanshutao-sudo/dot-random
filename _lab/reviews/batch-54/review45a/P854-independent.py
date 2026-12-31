from pathlib import Path
import sys,hashlib,json,subprocess,random
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
adj={i:{r*5+c for r in range(max(0,i//5-1),min(5,i//5+2)) for c in range(max(0,i%5-1),min(5,i%5+2))}-{i} for i in range(25)}
def initial():return dict(h=[0]*25,p=[[],[]],turn=0,phase='place',worker=None,win=None,reason='')
def clone(s):return json.loads(json.dumps(s))
def place(s,i):
 t=clone(s);t['p'][t['turn']].append(i)
 if t['p'][0] and len(t['p'][0])==2 and len(t['p'][1])==2:t.update(phase='move',turn=0)
 elif len(t['p'][t['turn']])==2:t['turn']=1
 return t
def moves(s):
 if s['phase']!='move' or s['win'] is not None:return []
 occ=set(sum(s['p'],[]));return sorted([[i,j] for i in s['p'][s['turn']] for j in adj[i]-occ if s['h'][j]<4 and s['h'][j]-s['h'][i]<=1])
def builds(s):
 if s['phase']!='build' or s['win'] is not None:return []
 return sorted(i for i in adj[s['worker']]-set(sum(s['p'],[])) if s['h'][i]<4)
def move(s,i,j):
 t=clone(s);ps=t['p'][t['turn']];ps[ps.index(i)]=j
 if s['h'][i]==2 and s['h'][j]==3:t.update(win=t['turn'],phase='over',reason='登上三层')
 else:t.update(worker=j,phase='build')
 return t
def build(s,i):
 t=clone(s);t['h'][i]+=1;t.update(turn=1-t['turn'],phase='move',worker=None)
 if not moves(t):t.update(win=1-t['turn'],phase='over',reason='对手无路可走')
 return t
rng=random.Random(459);cases=[];ex=[];wins={}
def task(s,fn,args):
 t=globals()[fn](s,*args);cases.append([s,fn,args]);ex.append([moves(s),builds(s),t]);return t
for _ in range(100):
 s=initial()
 while s['phase']=='place':s=task(s,'place',[rng.choice(sorted(set(range(25))-set(sum(s['p'],[]))))])
 while not s['win'] in [0,1]:
  choices=moves(s);assert choices;s=task(s,'move',rng.choice(choices))
  if s['win'] is not None:break
  s=task(s,'build',[rng.choice(builds(s))])
 wins[s['reason']]=wins.get(s['reason'],0)+1
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([s,k,a])=>[m.moves(s).sort((a,b)=>a[0]-b[0]||a[1]-b[1]),m.builds(s),m[k](s,...a)])))"
for i in range(0,len(cases),150):
 v=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases[i:i+150])]))
 assert v==ex[i:i+150],(i,next((j for j,(a,b) in enumerate(zip(v,ex[i:i+150])) if a!=b),None))
assert len(wins)==2
print('100 complete fresh games',len(cases),'states',wins)
