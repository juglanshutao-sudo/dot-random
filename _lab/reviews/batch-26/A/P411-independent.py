import json,sys,gzip,hashlib
from pathlib import Path
from decimal import Decimal as D
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest() in (p/'evidence/experiment-original.sha256').read_text();rows=json.loads(raw)
seen=set();mx=0;diff=[]
for r in rows:
 p,c,k=[D(str(r[z]))for z in ['p','c','k']];seen.add((p,c,k,r['viewport']))
 for m in r['measures']:
  parent=p*k;child=(c if m['mode']=='number'else p)*k;h=child*3
  values=[float(parent),float(child),float(h)]
  err=max(abs(m[z]-v)for z,v in zip(['parent','child','height'],values));mx=max(mx,err)
  assert err<=.08 and abs(m['error']-err)<1e-12
  for z,v in zip(['parent','child','height'],values):assert abs(m['prediction'][z]-v)<1e-10
 a,b,c=r['measures'];assert b['mode']=='em' and c['mode']=='px';assert all(b[z]==c[z]for z in ['parent','child','height'])
 diff.append(a['height']-b['height'])
assert len(seen)==len(rows)==72
print('72 actual archive groups, 216 CSS Decimal formulas, max error',mx,'number-em difference range',min(diff),max(diff),'PASS')
