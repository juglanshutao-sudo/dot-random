"""Independent Python serializer/deserializer & deterministic experiment oracle. No import of JS algorithms."""
import heapq,itertools,struct,math,json,base64,subprocess,random
from collections import Counter
from pathlib import Path

def tree(freq):
 h=[(n,b,b) for b,n in freq.items()];heapq.heapify(h)
 while len(h)>1:
  n,a,l=heapq.heappop(h);m,b,r=heapq.heappop(h);heapq.heappush(h,(n+m,min(a,b),(l,r)))
 return h[0][-1] if h else None

def codes(t,p='',out=None):
 if out is None:out={}
 if isinstance(t,int):out[t]=p
 elif t is not None:codes(t[0],p+'0',out);codes(t[1],p+'1',out)
 return out

def encode(b,f):
 prefix=(b'DRL1' if f=='RLE' else b'DHF1')+struct.pack('>I',len(b))
 if f=='RLE':
  data=[]
  for x,g in itertools.groupby(b):
   n=sum(1 for _ in g)
   while n: c=min(255,n);data.extend([c,x]);n-=c
  return prefix+bytes(data)
 fr=Counter(b);c=codes(tree(fr));bits=''.join(c[x]for x in b);payload=bytes(int(bits[i:i+8].ljust(8,'0'),2)for i in range(0,len(bits),8));head=struct.pack('>H',len(fr))+b''.join(struct.pack('>BI',v,fr[v])for v in sorted(fr))+struct.pack('>I',len(bits));return prefix+head+payload

def source(kind,n,seed):
 state=seed
 def R():
  nonlocal state;state=(1664525*state+1013904223)%2**32;return state/2**32
 out=[]
 if kind=='runs':
  while len(out)<n:
   length=1+int(R()*80);val=int(R()*16);out.extend([val]*length)
 else:
  for i in range(n):out.append(int(R()*256) if kind=='uniform' else (int(R()*4) if R()<.8 else int(R()*32)))
 return bytes(out[:n])
raw=json.loads(Path('evidence/experiment.json').read_text());rows=raw if isinstance(raw,list)else raw['rows'];assert len(rows)==72
for r in rows:
 b=source(r['kind'],r['n'],r['seed']);R=encode(b,'RLE');H=encode(b,'HUF');assert (len(R),len(H))==(r['rle'],r['huf']);assert r['rleHeader']==8 and r['rlePayload']==len(R)-8;head=14+5*len(set(b));assert (r['hufHeader'],r['hufPayload'],r['hufBits'])==(head,len(H)-head,struct.unpack('>I',H[head-4:head])[0]);assert r['verified']
rng=random.Random(613);cases=[b'',b'z',b'x'*255,b'x'*256,b'z'*32768,bytes(range(256)),b'A\x00\xff'*400,'中文🙂'.encode()]+[bytes(rng.randrange(256)for j in range(rng.randrange(800)))for i in range(60)]
rs=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(s=>{const src=Uint8Array.from(Buffer.from(s,'base64'));return Object.fromEntries(['RLE','HUF'].map(f=>[f,Buffer.from(M.encode(src,f).bytes).toString('base64')]))})))"],input=json.dumps([base64.b64encode(x).decode()for x in cases]).encode()))
for b,r in zip(cases,rs):
 for f in ('RLE','HUF'):assert base64.b64decode(r[f])==encode(b,f),(len(b),f)
# Feed independent encoded bytes to JS decoder, not author's own encoder.
data=[[base64.b64encode(encode(b,f)).decode(),base64.b64encode(b).decode()]for b in cases for f in ('RLE','HUF')]
z=subprocess.run(['node','-e',"const M=require('./model.js'),a=require('assert'),fs=require('fs');for(const [s,b]of JSON.parse(fs.readFileSync(0,'utf8'))){a.equal(Buffer.from(M.decode(Uint8Array.from(Buffer.from(s,'base64')))).toString('base64'),b)};console.log('independently serialized objects decoded exactly')"],input=json.dumps(data).encode(),capture_output=True,check=True);print(z.stdout.decode().strip())
print('P62 Python independent byte serializer: 72 fixed experiments all lengths/head/payload/bits exact;',len(cases),'edge and random buffers ×2 exact byte-for-byte encoding, independent decode verified')
