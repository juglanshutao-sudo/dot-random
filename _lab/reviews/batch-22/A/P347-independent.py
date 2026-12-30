import json,base64,gzip,hashlib,sys,subprocess,math
from pathlib import Path
p=Path(sys.argv[1]);raw=gzip.decompress((p/"evidence/experiment.json.gz").read_bytes()); rows=json.loads(raw); assert hashlib.sha256(raw).hexdigest() in (p/"evidence/experiment-original.sha256").read_text()
keys=['group','value','flag','note']
def source(r):
 st=r['seed'];out=[]
 def d():
  nonlocal st
  st=(st*1664525+1013904223)%2**32;return st
 for i in range(r['n']):
  a,b,c,q=map(lambda _:d(),range(4));k=r['kind']
  out.append(dict(group=f'组{a:x}-{i}' if k=='unique' else f'组{a*4//2**32}',value=None if k=='nullheavy' and b/2**32<.8 else int(b/2**32*(100000000 if k=='unique' else 10)),flag=c<2**31,note=None if k=='nullheavy' and q/2**32<.8 else f'记录{q:x}🙂' if k=='unique' else f'重复{q*3//2**32}'))
 return out
def check(r):
 data=r['data'];row=json.dumps(data,ensure_ascii=False,separators=(',',':')).encode();column=json.dumps({k:[z[k]for z in data]for k in keys},ensure_ascii=False,separators=(',',':')).encode()
 for k,raw in [('row',row),('column',column)]:
  z=r[k];compressed=base64.b64decode(z['base64'],validate=True)
  assert len(compressed)==z['gzip'] and len(raw)==z['raw'] and gzip.decompress(compressed)==raw
  decoded=json.loads(raw)
  if k=='column':decoded=[dict(zip(keys,v))for v in zip(*(decoded[k]for k in keys))]
  assert decoded==data
for r in rows:assert source(r)==r['data'];check(r)
assert len(rows)==108
print(len(rows),'raw cases exact UTF8 row/col and gzip bytes, independent decode, records',sum(r['n']for r in rows),'col raw wins',sum(r['column']['raw']<r['row']['raw']for r in rows),'col gzip wins',sum(r['column']['gzip']<r['row']['gzip']for r in rows),'row gzip wins',sum(r['row']['gzip']<r['column']['gzip']for r in rows),'PASS')
# edge actual encoding/measurement, including special JSON chars and maximum safe integers.
data=[[],[dict(group='a\n"\\',value=-9007199254740991,flag=False,note='🙂\u0000')],[dict(group='组',value=9007199254740991,flag=True,note=None)]*1024]
# Control escapes produced by Python match JSON.stringify except harmless Unicode surrogate restrictions. 
(p/'a-inputs.json').write_text(json.dumps(data,ensure_ascii=False))
extra=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');(async()=>{let out=[];for(let data of require('./a-inputs.json')){let z=await M.measure(data);for(let k of ['row','column'])z[k].base64=Buffer.from(z[k].compressed).toString('base64');out.push({data,...z})}console.log(JSON.stringify(out))})();"],cwd=p))
for r in extra:check(r)
print(len(extra),'extra edges: empty, escaped unicode/control and max1024 rows PASS')
