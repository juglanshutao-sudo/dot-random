import sys,hashlib,json,subprocess,random,itertools,runpy
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
L=runpy.run_path(str(Path(__file__).with_name('run-oracle.py')));rep=L['replacement'];fix=L['fixed']
def gen(seed,n,mode):
 a=[]
 for i in range(n):
  seed=(1664525*seed+1013904223)&0xffffffff
  a.append(i if mode=='asc' else n-i if mode=='desc' else (seed>>8)%(5 if mode=='repeat' else 10000))
 return a
rng=random.Random(797);cases=[]
for n in range(1,6):
 for a in itertools.product(range(3),repeat=n):
  for m in [1,2,4]:cases.append([list(a),m])
for seed in [0,1,4294967295,2026]:
 for n,m,mode in itertools.product([1,60,500],[1,8,64],['asc','desc','random','repeat']):cases.append([gen(seed,n,mode),m])
for _ in range(30):
 a=[rng.randrange(10000) for j in range(rng.randrange(1,500))];cases.append([a,rng.randrange(1,65)])
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([a,n])=>{let b=m.blocks(a,n),r=m.replacement(a,n);return [b,r,m.merge(b),m.merge(r.runs)]})))"
N=0
for i in range(0,len(cases),50):
 cs=cases[i:i+50];out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cs)]))
 for (a,m),(f,r,x,y) in zip(cs,out):
  assert f==fix(a,m) and r['runs']==rep(a,m) and r['peak']==min(len(a),m)
  assert x==y==sorted(a) and all(v==sorted(v) for v in r['runs'])
  N+=len(a)
print(len(cases),'fresh input/memory combinations,',N,'records; independent unsorted-pool min replacement selection exact runs and sorted merge truth')
rows=[json.loads(x) for x in (p/'evidence/experiment.log').read_text().splitlines() if x.startswith('{')]
for e in rows:
 count=[0,0];mn=[10**9]*2;mx=[0]*2;peak=0
 for j in range(1,41):
  a=gen((j*2654435761)&0xffffffff,e['n'],e['mode']);f,r=fix(a,e['m']),rep(a,e['m'])
  for k,v in enumerate([f,r]):
   count[k]+=len(v);mn[k]=min(mn[k],*map(len,v));mx[k]=max(mx[k],*map(len,v))
  peak=max(peak,min(e['m'],len(a)))
 assert e['totalRuns']==count and e['min']==mn and e['max']==mx and e['peak']==peak
 assert all(abs(x-e['n']*40/c)<1e-10 for x,c in zip(e['meanRunLength'],count))
assert len(rows)==16
print('all 640 archived workloads reproduced, exact lengths/min/max/count/slot peak')
