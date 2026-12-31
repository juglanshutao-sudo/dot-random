import sys,hashlib,json,random,subprocess
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def color(i):return int('7654321027416305147250364567012332107654630527415036147201234567'[i])
def initial():return dict(p=[[56+k for k in range(8)],list(reversed(range(8)))],turn=0,req=None,win=None,passes=[],last=None)
def targets(s):
 if s['win'] is not None:return []
 q=s['p'];t=s['turn'];occ=set(q[0]+q[1]);out=[]
 for k,i in enumerate(q[t]):
  if s['req'] not in (None,k):continue
  r,c=divmod(i,8)
  for v in range(64):
   j,h=divmod(v,8);dr=j-r;dc=h-c
   if dr==0 or dr*(1 if t else -1)<=0 or abs(dc) not in (0,abs(dr)):continue
   step=8*(1 if dr>0 else -1)+(0 if dc==0 else (1 if dc>0 else -1))
   if not any(i+step*z in occ for z in range(1,abs(dr)+1)):out.append([k,v])
 return out
def play(s,m):
 k,v=m;s=json.loads(json.dumps(s));t=s['turn'];s['p'][t][k]=v;s['passes']=[];s['last']=t
 if v//8==(0 if t==0 else 7):s.update(win=t,reason='抵达底线');return s
 s['turn']=1-t;s['req']=color(v);seen=set()
 while not targets(s):
  t,k=s['turn'],s['req'];a=f'{t}:{k}'
  if a in seen:s.update(win=1-s['last'],reason='死锁');break
  seen.add(a);s['passes'].append(a);s['req']=color(s['p'][t][k]);s['turn']=1-t
 return s
r=random.Random(682);cases=[];expected=[];passcount=0;deadlock=0
for _ in range(100):
 s=initial();step=0
 while s['win'] is None:
  m=targets(s);assert m
  x=r.choice(m);v=play(s,x);cases.append([s,x]);expected.append([sorted(m),v]);s=v;step+=1;passcount+=len(v['passes']);assert step<=112
 if s.get('reason')=='死锁':deadlock+=1
# explicit repeated-pass challenge with arbitrary positions: settle separately via JS
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([s,x])=>[m.moves(s).sort((a,b)=>a[0]-b[0]||a[1]-b[1]),m.play(s,...x)])))"
for i in range(0,len(cases),150):
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases[i:i+150])]))
 assert out==expected[i:i+150],(i,next((j for j,(a,b) in enumerate(zip(out,expected[i:i+150])) if a!=b),None))
print('100 seeded complete games, positions',len(cases),'passes',passcount,'deadlocks',deadlock)
# Deliberate reachable-rule position (not a claimed history): forced black 7 at square8 blocked by white 2 at0 and white 0 at1; forced white 2 then blocked by black7 at8 and black0 at9.
s=initial();s.update(p=[[9,24,25,26,27,28,29,8],[1,32,0,33,34,35,36,37]],req=7,last=1)
assert not targets(s);ss=json.loads(json.dumps(s));ss['turn']=1;ss['req']=2;assert not targets(ss)
assert color(s['p'][0][7])==2 and color(s['p'][1][2])==7
x=json.loads(subprocess.check_output(['node','-e',"let m=require(process.argv[1]);console.log(JSON.stringify(m.settle(JSON.parse(process.argv[2]))))",str((p/'core.js').resolve()),json.dumps(s)]));assert x['win']==0 and x['reason']=='死锁' and x['passes']==['0:7','1:2']
print('fresh forced two-state pass cycle terminates and last mover loses')
