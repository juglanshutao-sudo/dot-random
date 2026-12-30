import json,gzip,base64
from pathlib import Path
p=Path(__file__).parent
rows=json.loads((p/'evidence/experiment.json').read_text() if (p/'evidence/experiment.json').exists() else gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()));assert len(rows)==108
for r in rows:
 st=r['seed'];expected=[];kind=r['kind']
 for i in range(r['n']):
  q=[]
  for _ in range(4):
   st=(1664525*st+1013904223)%2**32;q.append(st/2**32)
  a,b,c,d=q
  expected.append({'group':'组'+format(int(a*4294967296),'x')+'-'+str(i) if kind=='unique' else '组'+str(int(a*4)),'value':None if kind=='nullheavy' and b<.8 else int(b*(100000000 if kind=='unique' else 10)),'flag':c<.5,'note':None if kind=='nullheavy' and d<.8 else '记录'+format(int(d*4294967296),'x')+'🙂' if kind=='unique' else '重复'+str(int(d*3))})
 assert expected==r['data']
 cols={k:[x[k] for x in expected] for k in ['group','value','flag','note']}
 for k,obj in [('row',expected),('column',cols)]:
  z=base64.b64decode(r[k]['base64'],validate=True);raw=gzip.decompress(z);txt=json.dumps(obj,separators=(',',':'),ensure_ascii=False).encode('utf8')
  assert raw==txt and len(z)==r[k]['gzip'] and len(raw)==r[k]['raw']
 assert [{k:v[i] for k,v in cols.items()} for i in range(r['n'])]==expected
print('PASS 108 actual gzip streams x2 independent Python exact bytes, seed replay, JSON column inversion and length')
