from pathlib import Path
import hashlib,gzip,json
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment-original.sha256').read_text().split()[0]
R=json.loads(raw);assert len(R)==72
seen=set();delta=0
for r in R:
 p,c,k=[r[x] for x in ['p','c','k']];seen.add((r['viewport'],p,c,k));assert len(r['measures'])==3
 for d in r['measures']:
  a=p*k;b=c*k if d['mode']=='number' else a
  expected=[a,b,3*b];actual=[d[x] for x in ['parent','child','height']]
  err=max(abs(x-y) for x,y in zip(actual,expected));delta=max(delta,err)
  assert err<.08 and abs(d['error']-err)<1e-10
assert len(seen)==72
print('PASS 72 recorded actual DOM groups ×3, independent computed vs used CSS line box heights max delta',delta)
