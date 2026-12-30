import json,sys,codecs,subprocess,gzip,hashlib
from pathlib import Path
p=Path(sys.argv[1])
if (p/'evidence/experiment.json.gz').exists():raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());rows=json.loads(raw); assert hashlib.sha256(raw).hexdigest() in (p/"evidence/experiment-original.sha256").read_text()
else:rows=json.loads((p/'evidence/experiment.json').read_text())
def check(r):
 raw=r['text'].encode('utf8');raw=raw[:-r['tail']]if r['tail'] else raw
 chunks=[];s=r['seed'];i=0;boundary=0
 while i<len(raw):
  step=r['size']
  if s is not None:s=(s*1664525+1013904223)%2**32;step=1+s*step//2**32
  j=min(i+step,len(raw));chunks.append(raw[i:j]);boundary+=int(j<len(raw)and raw[j]&192==128);i=j
 assert r['bytes']==list(raw) and r['chunks']==[list(x)for x in chunks] and r['boundary']==boundary
 d=codecs.getincrementaldecoder('utf8')('replace');stream=''.join(d.decode(c)for c in chunks)+d.decode(b'',final=True)
 separate=''.join(c.decode('utf8','replace')for c in chunks)
 assert stream==r['stream'] and separate==r['separate']
 for k,text in [('stream',stream),('separate',separate)]:
  assert r[k+'Replacement']==text.count('�') and r[k+'Exact']==(text==r['text'])
  try:
   if k=='stream':raw.decode('utf8','strict')
   else:
    for c in chunks:c.decode('utf8','strict')
   fatal=False
  except UnicodeDecodeError:fatal=True
  assert r[k+'Fatal']==fatal
for r in rows:check(r)
cases=[dict(text=s,size=n,tail=t,seed=seed)for s in ['\ufeff🙂','a'*3999+'é','🙂'*2000,'\u0000\r\né中🌈']for n in [1,32]for t in [0,1]for seed in [0,4294967295]]
(p/'a-inputs.json').write_text(json.dumps(cases,ensure_ascii=False))
extra=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(require('./a-inputs.json').map(z=>({...z,...M.run(z.text,z.size,z.tail,z.seed)}))))"],cwd=p))
for r in extra:check(r)
print(len(rows),'raw+',len(extra),'extreme, independent Python incremental/strict decoder/chunks/fatal/UTF8 BOM etc PASS')
