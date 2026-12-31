import pathlib,sys,json,statistics
p=pathlib.Path(sys.argv[1]);seed=12345
def rng(n):
 global seed
 seed=(seed*1664525+1013904223)&0xffffffff
 return (seed>>8)%n
def insertion(keys,rh):
 table={};swaps=0
 for key in keys:
  start=key%32;offset=0
  while True:
   i=(start+offset)%32
   if i not in table:table[i]=key;break
   other=table[i];d=(i-other)%32
   if rh and d<offset:
    table[i],key=key,other;start=key%32;offset=d;swaps+=1
   offset+=1
 return table,swaps
def look(table,k,rh):
 for d in range(32):
  pos=(k+d)%32
  if pos not in table or table[pos]==k or rh and (pos-table[pos])%32<d:return d+1
 return 32
refs=[]
for mode in ['uniform','two-homes','one-home']:
 for size in [8,24,32]:
  good=[[],[]];bad=[[],[]];swaps=0
  for t in range(20):
   keys={}
   while len(keys)<size:
    v=rng(2048);k=v if mode=='uniform' else v*(16 if mode=='two-homes' else 32);keys[k]=True
   for i in [0,1]:
    tab,s=insertion(keys,i);swaps+=s
    good[i].extend(look(tab,k,i) for k in keys);bad[i].extend(look(tab,k,i) for k in range(100000,100032))
  stats=lambda a:dict(mean=statistics.mean(a),max=max(a),variance=statistics.pvariance(a))
  refs.append(dict(mode=mode,size=size,samples=20,success=list(map(stats,good)),miss=list(map(stats,bad)),swaps=swaps))
data=[json.loads(l) for l in (p/'evidence/experiment.log').read_text().splitlines() if l.startswith('{')]
assert len(data)==len(refs)==9
for a,b in zip(data,refs):
 for k in ['mode','size','samples','swaps']:assert a[k]==b[k],(a,b,k)
 for k in ['success','miss']:
  for x,y in zip(a[k],b[k]):
   for z in x:assert abs(x[z]-y[z])<1e-9,(a,b,k,z)
print('9 archived matrices x20 generated datasets: all summary counts/means/max/variance reproduced independently')
