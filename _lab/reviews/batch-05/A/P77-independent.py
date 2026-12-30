import sys,json,subprocess,random,itertools
from pathlib import Path
import numpy as np
from scipy.sparse.csgraph import minimum_spanning_tree
p=Path(sys.argv[1])
rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==144
def generate(n,seed,kind):
 s=seed
 def rand():
  nonlocal s;s=(1664525*s+1013904223)%2**32;return s/2**32
 out=[]
 for i,j in itertools.combinations(range(n),2):
  if j==i+1 or rand()<(.8 if kind=='dense' else .22):
   out.append([i,j,int(rand()*3)-1 if kind=='ties' else int(rand()*40)-10])
 return out
def mst(n,edges):
 # Shift all edge weights positive: same optimum for fixed n−1 edges.
 shift=1-min([x[2] for x in edges]+[0])
 a=np.zeros((n,n),dtype=np.float64)
 for i,j,w in edges:a[i,j]=a[j,i]=w+shift
 t=minimum_spanning_tree(a);assert t.nnz==n-1
 return int(t.sum())-shift*(n-1)
def valid(n,edges,tree,w):
 assert len(tree)==n-1 and all(e in edges for e in tree) and sum(e[2] for e in tree)==w
 groups=[{i} for i in range(n)]
 for i,j,_ in tree:
  a=next(g for g in groups if i in g);b=next(g for g in groups if j in g)
  assert a is not b;groups.remove(a);groups.remove(b);groups.append(a|b)
 assert len(groups)==1
r=random.Random(399);extra=[(1,[])]
for n in range(2,19):
 for _ in range(10):
  e=[[i,j,r.randint(-1000000,1000000)] for i,j in itertools.combinations(range(n),2) if j==i+1 or r.random()<.35]
  r.shuffle(e);extra.append((n,e))
allcases=[(x['n'],x['input']) for x in rows]+extra
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([n,e])=>[m.kruskal(n,e),m.prim(n,e)])))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(allcases).encode()))
for i,((n,e),(k,q)) in enumerate(zip(allcases,out)):
 w=mst(n,e)
 for tree in [k,q]:valid(n,e,tree['edges'],w);assert tree['weight']==w
 if i<len(rows):
  row=rows[i];assert generate(n,row['seed'],row['type'])==e and row['weight']==w
  for key,tree in [('kruskal',k),('prim',q)]:
   assert row[key]['edges']==tree['edges'] and row[key]['checks']==tree['checks'] and row[key]['comparisons']==tree['comparison']
for kind in ('sparse','dense','ties'):
 print(kind,[(key,sum(x[key]['checks'] for x in rows if x['type']==kind)) for key in ['kruskal','prim']])
# independent exhaustive trees on smaller dense graphs
for n,e in allcases:
 if n>6:continue
 if len(e)>12:continue
 vals=[]
 for a in itertools.combinations(e,n-1):
  try:valid(n,e,list(a),sum(x[2] for x in a));vals.append(sum(x[2] for x in a))
  except AssertionError:pass
 assert min(vals)==mst(n,e)
print(len(allcases),'graphs, independent shifted SciPy MST; original archive, tree connectivity/acyclicity and small exhaustive reference')
