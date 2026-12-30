import json,gzip,hashlib,struct
from pathlib import Path
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment-original.sha256').read_text().split()[0]
R=json.loads(raw);assert len(R)==108
def enc(v):
 def h(t,n):
  if n<24:return bytes([t*32+n])
  for i,code,fmt in [(1,24,'B'),(2,25,'H'),(4,26,'I'),(8,27,'Q')]:
   if n<1<<(i*8):return bytes([t*32+code])+struct.pack('>'+fmt,n)
 if v is None:return b'\xf6'
 if isinstance(v,bool):return b'\xf5' if v else b'\xf4'
 if isinstance(v,int):return h(0,v) if v>=0 else h(1,-1-v)
 if isinstance(v,str):b=v.encode();return h(3,len(b))+b
 if isinstance(v,list):return h(4,len(v))+b''.join(map(enc,v))
 if isinstance(v,dict):return h(5,len(v))+b''.join(enc(k)+enc(a) for k,a in v.items())
 raise TypeError
total=0
for r in R:
 s=r['seed'];vals=[]
 for i in range(r['n']):
  q=[]
  for j in range(3):s=(1664525*s+1013904223)%2**32;q.append(s)
  a,b,c=q;t=r['profile']
  if t=='numbers':v=[a%48-24,b,None if c%2==0 else True]
  elif t=='text':v={'name':['中','alpha','🙂','记录'][a%4],'note':'样本'+format(b,'x'),'ok':c%2==0}
  else:v={'id':i,'v':[a%100-50,None if b%3==0 else b,'组'+str(c%8)],'flag':c%2==0}
  vals.append(v)
 assert vals==r['data'];d=enc(vals);assert list(d)==r['bytes'] and len(d)==r['cborBytes']
 assert len(json.dumps(vals,ensure_ascii=False,separators=(',',':')).encode())==r['jsonBytes']
 assert r['cborBytes']<r['jsonBytes'];total+=len(d)
print('PASS all 108 independently generated CBOR samples, struct big-endian canonical-head bytes',total,'and exact UTF8 JSON lengths; restricted subset')
