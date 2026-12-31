import pathlib,sys,json
from heap48 import heap_sim
p=pathlib.Path(sys.argv[1]);data=[json.loads(l) for l in (p/'evidence/experiment.log').read_text().splitlines() if l.startswith('{')]
def generate(seed,n,mode):
 t=seed;ops=[];size=0
 def rng():
  nonlocal t
  t=(t*1664525+1013904223)%2**32;return t>>8
 for i in range(n):
  push=mode=='bulk' or size==0 or rng()%100<60
  if push:
   ops.append({'op':'in','key':rng()%(5 if mode=='repeat' else 1000)});size+=1
  else:ops.append({'op':'out'});size-=1
 ops.extend({'op':'out'} for i in range(size));return ops
assert len(data)==9
for row in data:
 sums=[dict(ins=0,ext=0,total=0),dict(ins=0,ext=0,total=0)];win=[0,0,0];total=0
 for i in range(1,41):
  ops=generate(i*2654435761%2**32,row['n'],row['mode']);a,b=heap_sim(ops,2),heap_sim(ops,4);total+=len(ops)
  for j,g in enumerate([a,b]):
   for k in sums[j]:sums[j][k]+=g[k]
  win[0 if a['total']<b['total'] else 1 if a['total']>b['total'] else 2]+=1
 assert sums==[row['binary'],row['fourary']] and win==row['fewerComparisonsBinaryFourTie'] and total==row['operations']
print('9 archived matrices x40 seeds independently reproduced')
