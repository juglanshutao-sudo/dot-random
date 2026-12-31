from pathlib import Path
import sys,hashlib,json,subprocess,random
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
# Standard cards represented via destination index relative to center (row/column board cell delta).
cards=[(-10,5),(-7,-3,4,6),(-2,-6,6),(2,-4,4),(-2,-5,2),(-6,-4,-1,1),(-6,-1,1,6),(-4,-1,1,4),(-6,-4,4,6),(-6,-4,5),(-1,-5,5),(1,-5,5),(-5,4,6),(-1,-5,1),(-6,4,1),(-4,6,-1)]
stamps=[1,0,0,1,1,0,1,0,1,0,0,1,1,0,1,0]
# Transform delta into unique dy,dx for dx in [-2,2].
def offsets(i):
 return {(dr,dc) for dr in range(-2,3) for dc in range(-2,3) if 5*dr+dc in cards[i]}
def initial(deck):
 b=[None]*25
 for q in range(5):b[q]='1M' if q==2 else '1S';b[20+q]='0M' if q==2 else '0S'
 return {'b':b,'h':[deck[:2],deck[2:4]],'wait':deck[4],'turn':stamps[deck[4]],'win':None,'reason':''}
def targets(s):
 if s['win'] is not None:return []
 t=s['turn'];v=(-1 if t else 1);ans=[]
 for h,k in enumerate(s['h'][t]):
  O=offsets(k)
  for p in range(25):
   if s['b'][p] not in [f'{t}M',f'{t}S']:continue
   r,c=divmod(p,5)
   for q in range(25):
    if s['b'][q] in [f'{t}M',f'{t}S']:continue
    y,x=divmod(q,5)
    if ((y-r)*v,(x-c)*v) in O:ans.append([h,p,q])
 return ans
def play(s,m):
 h,p,q=m;t=s['turn'];x=json.loads(json.dumps(s))
 if p is not None:
  if s['b'][q]==f'{1-t}M':x.update(win=t,reason='夺帅')
  elif s['b'][p]==f'{t}M' and q==(2 if t==0 else 22):x.update(win=t,reason='入殿')
  x['b'][p]=None;x['b'][q]=s['b'][p]
 if x['win'] is None:x['h'][t][h],x['wait']=s['wait'],s['h'][t][h];x['turn']=1-t
 return x
rng=random.Random(892);cases=[];expected=[];wins={};passes=0
def task(s,m):
 v=play(s,m);cases.append([s,m]);expected.append([targets(s),v]);return v
for i in range(80):
 s=initial(rng.sample(range(16),5))
 for j in range(150):
  ts=targets(s);m=rng.choice(ts) if ts else [0,None,None];passes+=not ts;s=task(s,m)
  if s['win'] is not None:wins[s['reason']]=wins.get(s['reason'],0)+1;break
# White and red pass fixture blocked on leftmost column with no vertical movement.
s=initial([0,10,12,8,1]);s.update(b=[None]*25,turn=0);s['b'][0]='0S';s['b'][5]='0S';s['b'][10]='0M';s['b'][15]='0S';s['b'][20]='0S';s['b'][2]='1M';assert not targets(s);task(s,[1,None,None])
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([s,x])=>[m.moves(s).sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]),m.play(s,...x)])))"
for z in range(0,len(cases),120):
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases[z:z+120])]))
 assert out==expected[z:z+120],(z,next((j for j,(a,b) in enumerate(zip(out,expected[z:z+120])) if a!=b),None))
print('80 seeded trajectories (79 terminal),',len(cases),'states, endings',wins,'random passes',passes,'plus forced skip fixture')
