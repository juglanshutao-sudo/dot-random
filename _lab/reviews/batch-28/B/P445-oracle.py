from pathlib import Path
import json,itertools,collections
R=json.loads(Path('evidence/experiment.json').read_text());assert len(R)==162
keys=set();totals=collections.defaultdict(collections.Counter)
for r in R:
 n,t,s,mode=(r[k] for k in ('n','t','seed','mode'))
 key=(n,t,s,mode);assert key not in keys;keys.add(key)
 weights=[]
 for _ in range(n):
  s=(1664525*s+1013904223)%2**32
  if mode=='uniform':weights.append(s*(max(1,t//4)+2)//2**32)
  elif mode=='multiples':weights.append(6*(s*(t//6+2)//2**32))
  elif mode=='nearcap':weights.append((7*t)//10+s*((7*t)//10+2)//2**32)
  else:assert False
 assert weights==r['weights']
 # Set Minkowski sums; old set and shifted set are independent snapshots.
 reach={0}
 for w in weights:reach|={x+w for x in reach if x+w<=t}
 if n==8:
  brute={sum(w for i,w in enumerate(weights) if (m>>i)&1) for m in range(1<<n)}
  assert reach=={x for x in brute if x<=t}
 expected=sum(2**x for x in reach)
 assert expected==int(r['bitsetHex'],16)==int(r['scalarHex'],16)
 assert r['reachable']==(t in reach) and r['count']==len(reach)
 assert r['scalarUpdates']==sum(t+1-w for w in weights if w<=t)
 assert r['shiftRounds']==sum(w<=t for w in weights)
 assert r['scalarBytes']==t+1 and r['packedBytes']==(t+8)//8 and r['actualBits']==expected.bit_length()
 assert r['bruteChecked']==(n==8)
 totals[mode].update(dict(cases=1,reachable=int(t in reach),scalarUpdates=r['scalarUpdates'],shiftRounds=r['shiftRounds']))
print('PASS 162 regenerated weight sequences, independent set-convolution exact reachability, 54 exhaustive subset oracles, precise count and representation metrics')
print(dict(totals))
