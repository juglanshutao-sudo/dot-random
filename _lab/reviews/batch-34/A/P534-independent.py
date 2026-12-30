from common import *
import itertools
def start():
 return dict(b=[1]*5+[0]*7+[3]+[0]*7+[2]*5,turn=1,phase='soldier',win=0,why='')
def ends(s,i):
 b=s['b'];piece=3 if s['phase']=='neutron' else s['turn']
 if s['win'] or not(0<=i<25) or b[i]!=piece:return []
 r,c=divmod(i,5);result=[]
 for j,v in enumerate(b):
  if v:continue
  y,x=divmod(j,5);dy,dx=y-r,x-c
  if not (dy==0 or dx==0 or abs(dx)==abs(dy)):continue
  rr=(dy>0)-(dy<0);cc=(dx>0)-(dx<0);d=max(abs(dx),abs(dy))
  if any(b[(r+rr*k)*5+c+cc*k] for k in range(1,d)):continue
  y+=rr;x+=cc
  if 0<=x<5 and 0<=y<5 and b[y*5+x]==0:continue
  result.append(j)
 return result
def choices(s):return [(i,j) for i in range(25) for j in ends(s,i)]
def play(s,i,j):
 if j not in ends(s,i):return None
 b=s['b'].copy();b[j]=b[i];b[i]=0;n={**s,'b':b}
 if s['phase']=='neutron':
  if j<5 or j>=20:
   n.update(win=1 if j<5 else 2,why='中子到达底线');return n
  n['phase']='soldier'
 else:n.update(turn=3-s['turn'],phase='neutron')
 if not choices(n):n.update(win=3-n['turn'],why='无法完成回合')
 return n
def scenarios():
 rng=random.Random(534);replays={};samples=[];wins={}
 for k in range(100):
  s=start();path=[]
  for _ in range(240):
   opts=choices(s);assert opts
   i,j=rng.choice(opts);samples.append([s,i,j]);path.append([i,j]);s=play(s,i,j)
   if s['win']:
    tag=(s['why'],s['win']);wins[tag]=wins.get(tag,0)+1
    if tag not in replays or len(replays[tag])>len(path):replays[tag]=path
    break
 return samples,replays,wins
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='6c7121bfe50562744d08497754f288c23231706924f907e0bd5d32f2df88ffef'
 samples,replays,wins=scenarios()
 js='const M=require("./core");console.log(JSON.stringify('+json.dumps(samples)+'.map(([s,i,j])=>[s.b.map((_,k)=>M.moves(s,k)),M.play(s,i,j)])))'
 got=candidate(p,js);assert len(got)==len(samples)
 for (s,i,j),(m,t) in zip(samples,got):
  assert all(sorted(x)==ends(s,k) for k,x in enumerate(m));assert t==play(s,i,j)
 print('PASS',len(samples),'states all 25 sources and actual transitions;',wins,'terminal counts (independent random policy)')
 Path(__file__).with_name('P534-replays.json').write_text(json.dumps([dict(reason=k[0],win=k[1],path=v) for k,v in replays.items()]))
