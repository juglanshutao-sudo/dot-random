import json,gzip,statistics
from pathlib import Path
p=Path(__file__).parent/'evidence';f=p/'experiment.json';rows=json.loads(f.read_text() if f.exists() else gzip.decompress((p/'experiment.json.gz').read_bytes()));assert len(rows)==72
counts={'number':0,'em':0,'px':0};errors=[];deltas=[]
for r in rows:
 p0,c,k=r['p'],r['c'],r['k'];assert r['viewport'] in (320,1440)
 for m in r['measures']:
  want=(p0*k,(c if m['mode']=='number' else p0)*k);actual=(m['parent'],m['child'],m['height'])
  e=max(abs(want[0]-actual[0]),abs(want[1]-actual[1]),abs(3*want[1]-actual[2]));assert e<=.08
  errors.append(e);counts[m['mode']]+=1
 n,e,px=r['measures'];deltas.append(n['height']-e['height']);assert abs(e['height']-px['height'])<=.08
print(f'PASS {len(rows)} actual DOM groups ×3 independently computed CSS reference; max abs error {max(errors):.8f}px; number vs em height difference range {min(deltas):.6f}..{max(deltas):.6f}px; distinct {sum(abs(x)>.08 for x in deltas)}/{len(deltas)}')
