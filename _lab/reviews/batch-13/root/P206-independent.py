from pathlib import Path
import sys,json,math,collections
rows=json.loads((Path(sys.argv[1])/'evidence/experiment.json').read_text());assert len(rows)==120
def hash32(x,seed):
 u=(int(x)^int(seed))%(2**32)
 u=((u^(u//65536))*0x85ebca6b)%(2**32);u=((u^(u//8192))*0xc2b2ae35)%(2**32)
 return u^(u//65536)
metrics=collections.defaultdict(list);count=0
for row in rows:
 hashes=[f'{hash32(v,row["seed"]):032b}' for v in row['input']];d=len(set(row['input']))
 assert len(hashes)==row['n']
 for v in row['runs']:
  p=v['p'];m=2**p;reg=[0]*m
  for h in hashes:
   idx=int(h[:p],2);tail=h[p:];rank=len(tail)-len(tail.lstrip('0'))+1;reg[idx]=max(reg[idx],rank)
  assert reg==v['registers'];z=reg.count(0);alpha={16:.673,32:.697,64:.709}.get(m,.7213/(1+1.079/m));raw=alpha*m*m/math.fsum(2.**(-x) for x in reg);corrected=raw<=2.5*m and z>0;e=m*math.log(m/z) if corrected else raw;rel=(e-d)/d if d else None
  assert v['zeros']==z and v['corrected']==corrected and v['exact']==d and abs(raw-v['raw'])<1e-10 and abs(e-v['estimate'])<1e-10 and abs(rel-v['relative'])<1e-12
  metrics[p].append(rel);count+=1
assert count==360
for p,a in metrics.items():print(p,len(a),'MAE',math.fsum(map(abs,a))/len(a),'RMSE',math.sqrt(math.fsum(x*x for x in a)/len(a)),'max',max(map(abs,a)))
print('120 raw streams, 360 estimates, all registers and counts exactly reproduced')
