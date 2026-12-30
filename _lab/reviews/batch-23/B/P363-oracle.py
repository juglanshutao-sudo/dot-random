import codecs,json,gzip
from pathlib import Path
p=Path('evidence/experiment.json');R=json.loads(p.read_text() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes()))
assert len(R)==384
total=0;cross=0
for r in R:
 bs=r['text'].encode();bs=bs[:len(bs)-r['tail']];s=r['seed'];chunks=[];i=0
 while i<len(bs):
  n=r['size']
  if s is not None:s=(1664525*s+1013904223)%2**32;n=1+s*n//2**32
  chunks.append(bs[i:i+n]);i+=n
 assert list(bs)==r['bytes'] and list(map(list,chunks))==r['chunks']
 dec=codecs.getincrementaldecoder('utf-8')('replace');actual=''.join(dec.decode(x,False) for x in chunks)+dec.decode(b'',True)
 sep=''.join(c.decode('utf-8','replace') for c in chunks)
 assert actual==r['stream'] and sep==r['separate'],r
 def fatal(chunks):
  try:
   for b in chunks:b.decode('utf-8','strict')
   return False
  except UnicodeDecodeError:return True
 assert r['streamFatal']==fatal([bs]) and r['separateFatal']==fatal(chunks)
 assert r['streamReplacement']==actual.count('\ufffd') and r['separateReplacement']==sep.count('\ufffd')
 assert r['streamExact']==(actual==r['text']) and r['separateExact']==(sep==r['text'])
 size=0;bnd=0
 for c in chunks[:-1]:size+=len(c);bnd+=(bs[size]&192)==128
 assert bnd==r['boundary'];cross+=bnd;total+=len(bs)
print('PASS',len(R),'independent Python incremental codecs, exact bytes/chunks',total,'cross boundaries',cross,'fatal & replacement incl BOM/tail')
