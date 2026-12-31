import sys,pathlib,random,json,subprocess,collections
p=pathlib.Path(sys.argv[1]);r=random.Random(75247);cases=[]
for i in range(100):
 n=r.randrange(1,51);pa=[r.randrange(v) for v in range(1,n)];colors=[r.randrange(10) for v in range(n)];cases.append([colors,pa])
out=json.loads(subprocess.check_output(['node','-e',f'const m=require({json.dumps(str(p/"model.js"))});console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0)).map(x=>m.solve(...x))))'],input=json.dumps(cases).encode()))
from oracles47 import subtree_freq
for (colors,pa),o in zip(cases,out):
 freq=subtree_freq(pa,colors)
 for v,c in enumerate(colors):
  agg=collections.Counter({c:1});cost=0
  for child,parent in enumerate(pa,1):
   if parent!=v:continue
   childfreq=freq[child]
   cost+=len(agg) if sum(agg.values())<sum(childfreq.values()) else len(childfreq)
   agg+=childfreq
  assert cost==o['records'][v]['moves'],(v,cost,o)
print('100 additional trees independently verified per-node moved color entry counts')
