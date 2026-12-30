import gzip,json,codecs
from pathlib import Path
p=Path(__file__).parent/'evidence';f=p/'experiment.json'
rows=json.loads(f.read_text() if f.exists() else gzip.decompress((p/'experiment.json.gz').read_bytes()))
for r in rows:
 orig=r['text'].encode('utf-8');data=orig[:len(orig)-r['tail']];assert list(data)==r['bytes']
 chunks=[];pos=0;state=r['seed']
 while pos<len(data):
  n=r['size']
  if state is not None:
   state=(1664525*state+1013904223)%2**32;n=1+int(state/2**32*n)
  chunks.append(data[pos:pos+n]);pos+=n
 assert [list(c) for c in chunks]==r['chunks']
 dec=codecs.getincrementaldecoder('utf-8')(errors='replace');stream=''.join(dec.decode(c,False) for c in chunks)+dec.decode(b'',True)
 independent=''.join(c.decode('utf-8','replace') for c in chunks)
 assert stream==r['stream'] and independent==r['separate']
 assert stream.count('�')==r['streamReplacement'] and independent.count('�')==r['separateReplacement']
 off=0;cross=0
 for c in chunks[:-1]:
  off+=len(c);cross+=((data[off]&192)==128)
 assert cross==r['boundary']
 for value,k in [(data,'streamFatal')]:
  try:value.decode('utf-8');fatal=False
  except UnicodeDecodeError:fatal=True
  assert fatal==r[k]
 assert (stream==r['text'])==r['streamExact'] and (independent==r['text'])==r['separateExact']
print(f'PASS {len(rows)} independent Python incremental UTF8 / chunk replacement, seeded chunks, crossed boundaries and tail handling')
