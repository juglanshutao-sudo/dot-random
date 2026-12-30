import json,random,subprocess
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text())
assert len(rows)==144
def oracle(points,q):
 best=min(points,key=lambda p:((p['x']-q['x'])**2+(p['y']-q['y'])**2,p['id']))
 d=(best['x']-q['x'])**2+(best['y']-q['y'])**2
 # Independently iterative stack of subtree ranges; pruning checked on return from near child.
 # We reconstruct the specified median split, and evaluate trace only (answer is brute-force).
 stack=[(points,0,None)];vis=[];bkey=(float('inf'),float('inf'))
 while stack:
  subset,level,threshold=stack.pop()
  if not subset or (threshold is not None and threshold>bkey[0]):continue
  axis='xy'[level%2];p=sorted(subset,key=lambda x:(x[axis],x['id']));k=len(p)//2;mid=p[k]
  bkey=min(bkey,((mid['x']-q['x'])**2+(mid['y']-q['y'])**2,mid['id']))
  vis.append(mid['id']);delta=q[axis]-mid[axis];near,far=(p[:k],p[k+1:])if delta<0 else(p[k+1:],p[:k])
  stack.append((far,level+1,delta**2));stack.append((near,level+1,None))
 return dict(point=best,distance2=d,visits=len(vis),visited=vis),dict(point=best,distance2=d,visits=len(points))
for r in rows:
 for q in r['results']:
  a,b=oracle(r['p'],q['q']);assert q['kd']==a and q['linear']==b
rng=random.Random(123);cases=[]
for i in range(100):
 p=[dict(id=j-40,x=rng.randrange(-7,8),y=rng.randrange(-7,8))for j in range(1+rng.randrange(80))]
 rng.shuffle(p);q=dict(x=rng.randrange(-10,11),y=rng.randrange(-10,11));cases.append([p,q])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([p,q])=>[M.nearest(p,q),M.linear(p,q)])))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (p,q),r in zip(cases,o):assert list(oracle(p,q))==r
print(len(rows),'raw point sets;',5*len(rows),'query results and visit traces; 100 randomized ties and negative coords, all matched brute-force and stack traversal')
