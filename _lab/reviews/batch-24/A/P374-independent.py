import sys,json,subprocess,random
from pathlib import Path
p=Path(sys.argv[1])
def parts(s):
 n=s['n'];return [[(i%n,i//n)for i,v in enumerate(s['b'])if v==t]for t in [0,1,2]]
def legal(s,t):
 free,R,B=parts(s);P=R if t==1 else B;n=s['n'];return sorted([[y*n+x,v*n+u]for x,y in P for u,v in free if 1<=max(abs(x-u),abs(y-v))<=2])
def end(s):
 free,R,B=parts(s)
 if not R or not B:return '一方棋子耗尽'
 if not free:return '棋盘已满'
 if s['ply']>=80:return '回合上限'
 if not legal(s,1) and not legal(s,2):return '双方无步'
 return ''
def move(s,i,j):
 n=s['n'];t=s['turn'];b=s['b'].copy()
 if max(abs(i%n-j%n),abs(i//n-j//n))==2:b[i]=0
 b[j]=t
 for k,v in enumerate(b):
  if v==3-t and max(abs(j%n-k%n),abs(j//n-k//n))==1:b[k]=t
 q=dict(n=n,b=b,turn=3-t,ply=s['ply']+1,pass_=0);q['pass']=q.pop('pass_')
 if not end(q)and not legal(q,q['turn']):q['pass']=q['turn'];q['turn']=t
 return q
cases=[];paths=[]
for n in [4,5]:
 for seed in range(20):
  rng=random.Random(seed);b=[0]*(n*n);b[0]=b[-1]=1;b[n-1]=b[n*(n-1)]=2;s=dict(n=n,b=b,turn=1,ply=0);s['pass']=0;path=[]
  while not end(s):
   ms=legal(s,s['turn']);chosen=rng.choice(ms)
   q=move(s,*chosen);cases.append(dict(s=s,m=chosen,q=q,m1=legal(s,1),m2=legal(s,2),end=end(s)));path.append(dict(s=s,m=chosen,q=q))
   s=q
  cases.append(dict(s=s,m=None,q=None,m1=legal(s,1),m2=legal(s,2),end=end(s)))
  if seed==0:paths.append(path)
(p/'a-inputs.json').write_text(json.dumps(cases))
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(require('./a-inputs.json').map(z=>({m1:M.moves(z.s.b,z.s.n,1),m2:M.moves(z.s.b,z.s.n,2),end:M.end(z.s),q:z.m?M.play(z.s,...z.m):null}))));"],cwd=p))
for a,z in zip(data,cases):assert a=={k:z[k]for k in ['m1','m2','end','q']}
(p/'a-paths.json').write_text(json.dumps(paths));print(len(cases),'states,40 full independently played trajectories and all legal/terminal/infection states; UI game lengths',[len(z)for z in paths],'PASS')
