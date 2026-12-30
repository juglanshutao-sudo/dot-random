import sys, json, math
from pathlib import Path
p=Path(sys.argv[1]);r=json.loads((p/'evidence/experiment.json').read_text());assert len(r)==180
for x in r:
 s=x['seed']; a=[]
 for _ in range(x['n']):
  s=(1664525*s+1013904223)%2**32;w=1+math.floor(s/2**32*20);s=(1664525*s+1013904223)%2**32;v=1+math.floor(s/2**32*60);a.append((w,v))
 c=int(sum(w for w,v in a)*x['fraction']);assert c==x['capacity']
 states={0:0}
 for w,v in a:
  new=states.copy()
  for old_w,old_v in states.items():
   if old_w+w<=c:new[old_w+w]=max(new.get(old_w+w,-1),old_v+v)
  states=new
 assert max(states.values())==x['dp'];assert states[x['dpWeight']]==x['dp']
 used=val=0
 for i,(w,v) in sorted(enumerate(a),key=lambda iv:(-iv[1][1]/iv[1][0],iv[0])):
  if used+w<=c:used+=w;val+=v
 assert val==x['greedy'] and used==x['greedyWeight'];assert x['gap']==x['dp']-val
assert sum(x['gap']>0 for x in r)==70
print('Independent sparse-weight state enumeration of 180 experiment rows: all optima, weights and greedy selections match; 70 counterexamples')
