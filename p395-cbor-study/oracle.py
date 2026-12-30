import json,gzip
from pathlib import Path
p=Path(__file__).parent/'evidence';f=p/'experiment.json';rows=json.loads(f.read_text() if f.exists() else gzip.decompress((p/'experiment.json.gz').read_bytes()));assert len(rows)==108
def head(t,n):
 if n<24:return bytes([t*32+n])
 for k,l in [(24,1),(25,2),(26,4),(27,8)]:
  if n<1<<(8*l):return bytes([t*32+k])+n.to_bytes(l,'big')
 raise ValueError
def enc(v):
 if v is None:return b'\xf6'
 if type(v) is bool:return b'\xf5' if v else b'\xf4'
 if type(v) is int:return head(0,v)if v>=0 else head(1,-1-v)
 if type(v) is str:
  b=v.encode();return head(3,len(b))+b
 if type(v) is list:return head(4,len(v))+b''.join(map(enc,v))
 if type(v) is dict:return head(5,len(v))+b''.join(enc(k)+enc(a) for k,a in v.items())
 raise ValueError
for r in rows:
 st=r['seed'];data=[]
 for i in range(r['n']):
  v=[]
  for _ in range(3):
   st=(1664525*st+1013904223)%2**32;v.append(st)
  a,b,c=v;p0=r['profile']
  data.append([a%48-24,b,None if c%2==0 else True] if p0=='numbers' else {'name':['中','alpha','🙂','记录'][a%4],'note':'样本'+format(b,'x'),'ok':c%2==0} if p0=='text' else {'id':i,'v':[a%100-50,None if b%3==0 else b,'组'+str(c%8)],'flag':c%2==0})
 assert data==r['data'];b=enc(data);j=json.dumps(data,ensure_ascii=False,separators=(',',':')).encode()
 assert list(b)==r['bytes'] and len(b)==r['cborBytes'] and len(j)==r['jsonBytes']
print('PASS 108 cases independent Python direct RFC8949 byte encoding + exact compact UTF8 JSON and seed replay')
