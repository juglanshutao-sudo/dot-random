from pathlib import Path
import json,sys,math,collections
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==288
for r in rows:
 s=r['seed'];w,d,n=r['width'],r['depth'],r['length']
 def u():
  global s;s=(1664525*s+1013904223)%2**32;return s/2**32
 if r['type']=='uniform':a=[int(u()*64) for _ in range(n)]
 elif r['type']=='skew':a=[int(u()**3*64) for _ in range(n)]
 else:a=[i//30%16*4+int(u()*4) for i in range(n)]
 counts=collections.Counter(a);s=r['seed']+1000;params=[(1+int(u()*256),int(u()*257)) for i in range(d)];assert list(map(list,params))==r['params'];tab=[];buckets=[]
 for aa,bb in params:
  hashes=[((aa*k+bb)%257)%w for k in range(128)];buckets.append(hashes);row=[sum(v for key,v in counts.items() if hashes[key]==slot) for slot in range(w)];assert sum(row)==n;tab.append(row)
 assert tab==r['table'];err=[]
 for k,row in enumerate(r['rows']):
  bs=[i[k] for i in buckets];val=min(tab[i][slot] for i,slot in enumerate(bs));assert row==dict(key=k,actual=counts[k],estimate=val,error=val-counts[k],buckets=bs);err.append(val-counts[k]);assert err[-1]>=0
 assert abs(sum(err)/128-r['mean'])<1e-12 and sorted(err)[math.ceil(.95*128)-1]==r['p95'] and max(err)==r['max'] and sum(e>0 for e in err)==r['positive']
print('Independent histogram-first bucket aggregation: all 288 stream/parameter combinations, 36864 exact/estimated per-key records and matrices matched; no underestimates')
