from pathlib import Path
import sys,json,itertools,collections
p=Path(sys.argv[1])
rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==27
def replay(A,B,cap,tile,mode,validate_trace=False):
 n=len(A);cache=[];hit=miss=0;per=dict.fromkeys('ABC',0);trace=[]
 def touch(name,i,j,op):
  nonlocal hit,miss
  key=f'{name}:{(i*n+j)//4}'
  was=key in cache
  if was:hit+=1;cache.remove(key)
  else:
   miss+=1;per[name]+=1
   if len(cache)==cap:cache.pop(0)
  cache.append(key)
  if validate_trace:trace.append(dict(line=key,hit=was,op=op,i=i,j=j))
 indices=list(itertools.product(range(n),repeat=3))
 if mode=='blocked':indices.sort(key=lambda x:tuple(v//tile for v in x)+x)
 C=[[0]*n for _ in range(n)]
 for i,j,k in indices:
  touch('A',i,k,'R');touch('B',k,j,'R');touch('C',i,j,'R')
  C[i][j]+=A[i][k]*B[k][j];touch('C',i,j,'W')
 return dict(C=C,hits=hit,misses=miss,accesses=hit+miss,per=per,trace=trace)
wins=losses=0
for r in rows:
 A,B=r['A'],r['B'];n=len(A);C=[[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
 for mode in ('naive','blocked'):
  e=replay(A,B,r['cap'],r['b'],mode);assert r[mode]==e and e['C']==C and e['accesses']==4*n**3,(r['n'],r['cap'],r['b'],mode)
 wins+=r['blocked']['misses']<r['naive']['misses'];losses+=r['blocked']['misses']>r['naive']['misses']
assert len({(r['n'],r['cap'],r['b']) for r in rows})==27
ex=json.loads((p/'evidence/trace-example.json').read_text())
for mode in ('naive','blocked'):
 v=replay(ex['A'],ex['B'],4,2,mode,True);assert ex[mode]==v
print('27 trials; exact product plus independent LRU event replay (including 2 explicit complete traces) PASS;',wins,losses,27-wins-losses,'wins/losses/ties')
