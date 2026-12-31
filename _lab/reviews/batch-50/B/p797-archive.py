import pathlib,sys,json,math
from oracles50 import replacement_selection
p=pathlib.Path(sys.argv[1]);data=[json.loads(l) for l in (p/'evidence/experiment.log').read_text().splitlines() if l.startswith('{')]
assert len(data)==16
for row in data:
 n,m,mode=row['n'],row['m'],row['mode'];cnt=[0,0];minlen=[math.inf]*2;maxlen=[0,0]
 for i in range(1,41):
  seed=i*2654435761%2**32;a=[]
  for j in range(n):
   seed=(1664525*seed+1013904223)%2**32
   a.append(j if mode=='asc' else n-j if mode=='desc' else (seed>>8)%5 if mode=='repeat' else (seed>>8)%10000)
  runs=[[sorted(a[i:i+m]) for i in range(0,n,m)],replacement_selection(a,m)]
  for k,x in enumerate(runs):cnt[k]+=len(x);minlen[k]=min(minlen[k],min(map(len,x)));maxlen[k]=max(maxlen[k],max(map(len,x)));assert sorted(y for run in x for y in run)==sorted(a)
 assert cnt==row['totalRuns'] and minlen==row['min'] and maxlen==row['max'] and row['peak']==m and row['meanRunLength']==[n*40/c for c in cnt]
print('16 archived matrices ×40 seeds reproduced by independent two heaps')
