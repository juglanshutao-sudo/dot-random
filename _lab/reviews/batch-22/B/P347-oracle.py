from pathlib import Path
import json,gzip,base64
p=Path('evidence/experiment.json');R=json.loads(p.read_text() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes()))
assert len(R)==108
keys=['group','value','flag','note'];stats={}
for r in R:
 s=r['seed'];data=[];kind=r['kind']
 def rng():
  global s
  s=(s*1664525+1013904223)%2**32
  return s
 for i in range(r['n']):
  a,b,c,d=[rng() for j in range(4)]
  data.append(dict(group='组'+format(a,'x')+'-'+str(i) if kind=='unique' else '组'+str(a*4//2**32),value=None if kind=='nullheavy' and b/2**32<.8 else b*(10**8 if kind=='unique' else 10)//2**32,flag=c<2**31,note=None if kind=='nullheavy' and d/2**32<.8 else '记录'+format(d,'x')+'🙂' if kind=='unique' else '重复'+str(d*3//2**32)))
 assert data==r['data']
 expected={'row':data,'column':{key:[row[key] for row in data] for key in keys}}
 for k,v in expected.items():
  rep=json.dumps(v,ensure_ascii=False,separators=(',',':')).encode();b=base64.b64decode(r[k]['base64'],validate=True)
  assert len(rep)==r[k]['raw'] and len(b)==r[k]['gzip'] and gzip.decompress(b)==rep
 st=stats.setdefault(kind,[0,0,0,0,0]);st[0]+=r['column']['raw']<r['row']['raw'];st[1]+=r['column']['gzip']<r['row']['gzip'];st[2]+=r['column']['gzip']>r['row']['gzip'];st[3]+=r['column']['gzip']==r['row']['gzip'];st[4]+=r['n']
print('PASS 108 exact seeded row arrays, both serialized UTF8 and gzip raw bytes reversible; group raw win/gzip win/loss/tie/records',stats)
