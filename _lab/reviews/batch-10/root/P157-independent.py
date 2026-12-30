from pathlib import Path
import json,sys,struct
rows=json.loads((Path(sys.argv[1])/'evidence/experiment.json').read_text());assert len(rows)==120
def gen(seed,n,typ):
 s=seed
 a=[]
 for i in range(n):
  s=(1664525*s+1013904223)%2**32
  a.append(100000+s*21//2**32-10 if typ=='stable' else 10000+i*17+s*7//2**32 if typ=='trend' else -64+s*3//2**32 if i%2 else 63-s*3//2**32)
 return a
def encode(seq,delta):
 vals=([seq[0]]+[b-a for a,b in zip(seq,seq[1:])]) if delta and seq else seq
 out=bytearray((b'DZV1' if delta else b'ZZV1')+struct.pack('<I',len(seq)))
 for v in vals:
  z=(abs(v)<<1)-(v<0);groups=max(1,(z.bit_length()+6)//7)
  out.extend(((z>>(7*i))&127)|(128 if i+1<groups else 0) for i in range(groups))
 return list(out)
total={};nval=0
for r in rows:
 a=gen(r['seed'],r['n'],r['type']);assert a==r['input'];nval+=len(a)
 sizes=[]
 for key,delta in [('raw',False),('delta',True)]:
  x=encode(a,delta);assert x==r[key] and len(x)==r[key+'Bytes'];sizes.append(len(x))
 t=total.setdefault(r['type'],[0,0]);t[0]+=sizes[0];t[1]+=sizes[1]
print(f'120 workloads; {nval} regenerated signed integers; complete byte streams exact:',total)
assert total['jump'][1]>total['jump'][0] and total['stable'][1]<total['stable'][0]
