import sys,json,itertools,statistics,csv
from pathlib import Path
from fractions import Fraction
p=Path(sys.argv[1]); rows=json.loads((p/'evidence/raw.json').read_text())
assert len(rows)==18
for g in rows:
 seed=g['seed'];e=[]
 for a,b in itertools.product(range(6),repeat=2):
  seed=(seed*1664525+1013904223)%2**32
  probability={'uniform':.42,'sparse':.2,'biased':.65 if a<2 or b>3 else .17}[g['kind']]
  if seed/2**32<probability:e.append([a,b])
 assert e==g['edges']
 # Pairwise crossing costs: if right i precedes j, inversion of their left endpoint lists.
 adj={b:[a for a,k in e if k==b] for b in range(6)}
 C={(i,j):sum(a>b for a in adj[i] for b in adj[j]) for i,j in itertools.permutations(range(6),2)}
 def cost(o):return sum(C[i,j] for i,j in itertools.combinations(o,2))
 order0=tuple(range(6))
 def key(b,typ):
  a=adj[b]
  return (0,Fraction(sum(a),len(a)) if typ=='bary' else Fraction(statistics.median(a)),b) if a else (1,0,b)
 for name,o in [('initial',order0)]+[(k,tuple(sorted(order0,key=lambda b:key(b,k)))) for k in ['bary','median']]:
  assert list(o)==g[name]['order'] and cost(o)==g[name]['count']
 # DP over right-layer subsets: exact optimum independent of author's permutation search.
 dp={0:0}
 for mask in range(1,64):
  v=[a for a in range(6) if mask>>a&1]
  dp[mask]=min(dp[mask^(1<<a)]+sum(C[b,a] for b in v if b!=a) for a in v)
 assert dp[63]==g['optimal']['count']==cost(g['optimal']['order'])
 assert tuple(g['optimal']['order'])==min(o for o in itertools.permutations(order0) if cost(o)==dp[63])
with (p/'evidence/metrics.csv').open() as f:
 for c,g in zip(csv.DictReader(f),rows):
  assert c['kind']==g['kind'] and int(c['seed'])==g['seed'] and int(c['edges'])==len(g['edges'])
  assert all(int(c[k])==g[k]['count'] for k in ('initial','bary','median','optimal'))
print('PASS',len(rows),'LCG edge matrices, exact mean/median with empty nodes, pair inversion matrix, 64-subset DP & lex optimum tie; totals',{k:sum(g[k]['count'] for g in rows) for k in ('initial','bary','median','optimal')})
