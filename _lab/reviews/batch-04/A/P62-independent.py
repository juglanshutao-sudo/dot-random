from pathlib import Path
from collections import Counter
import sys,json,subprocess,struct,heapq,itertools,base64,random
p=Path(sys.argv[1]).resolve()
def generate(kind,n,seed):
 s=seed;b=[]
 def rnd():
  nonlocal s
  s=(1664525*s+1013904223)&0xffffffff
  return s/2**32
 if kind=='runs':
  while len(b)<n:
   length=1+int(rnd()*80);v=int(rnd()*16);b.extend([v]*min(length,n-len(b)))
 else:
  for _ in range(n): b.append(int(rnd()*256) if kind=='uniform' else int(rnd()*4) if rnd()<.8 else int(rnd()*32))
 return bytes(b)
def codebook(freq):
 q=[(v,k,k) for k,v in freq.items()];heapq.heapify(q)
 while len(q)>1:
  l=heapq.heappop(q);r=heapq.heappop(q)
  heapq.heappush(q,(l[0]+r[0],min(l[1],r[1]),(l[2],r[2])))
 book={}
 def walk(node,prefix):
  if isinstance(node,int): book[node]=prefix
  else:walk(node[0],prefix+'0');walk(node[1],prefix+'1')
 if q:walk(q[0][2],'')
 return book
def encode(raw,format):
 n=len(raw)
 if format=='RLE':
  body=bytearray()
  for v,group in itertools.groupby(raw):
   cnt=sum(1 for _ in group)
   for x in [255]*(cnt//255)+([cnt%255] if cnt%255 else []):body+=bytes([x,v])
  return b'DRL1'+struct.pack('>I',n)+body,(8,len(body),0)
 freq=Counter(raw);book=codebook(freq);bits=''.join(book[x] for x in raw)
 payload=bytes(int((bits[i:i+8]+'0000000')[:8],2) for i in range(0,len(bits),8))
 header=b'DHF1'+struct.pack('>IH',n,len(freq))+b''.join(struct.pack('>BI',k,v) for k,v in sorted(freq.items()))+struct.pack('>I',len(bits))
 return header+payload,(len(header),len(payload),len(bits))
def decode(data):
 magic=data[:4];n=struct.unpack('>I',data[4:8])[0]
 if magic==b'DRL1':
  raw=b''.join(bytes([sym])*c for c,sym in zip(data[8::2],data[9::2]))
  assert len(raw)==n;return raw
 assert magic==b'DHF1'
 count=struct.unpack('>H',data[8:10])[0];fre=Counter(dict(struct.unpack('>BI',data[i:i+5]) for i in range(10,10+count*5,5)))
 h=14+count*5;length=struct.unpack('>I',data[h-4:h])[0]
 assert len(data)==h+(length+7)//8 and sum(fre.values())==n
 if count==0:return b''
 if count==1:return bytes([next(iter(fre))])*n
 book={v:k for k,v in codebook(fre).items()};bits=''.join(f'{v:08b}' for v in data[h:])[:length]
 out=bytearray();s=''
 for v in bits:
  s+=v
  if s in book:out.append(book[s]);s=''
 assert not s and len(out)==n and Counter(out)==fre
 return bytes(out)
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==72
cases=[generate(x['kind'],x['n'],x['seed']) for x in archive]
r=random.Random(486)
cases.extend([b'',b'\x00',b'\xff'*255,b'\xff'*256,b'\x00'*32768,bytes(range(256)),('雪🐧\0汉字'*5).encode(), bytes(range(256))*128])
cases.extend(bytes(r.randrange(256) for _ in range(n)) for n in [2,9,41,100,511,1024])
js="""const M=require(process.argv[1]);let cases=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(cases.map(b64=>{let raw=new Uint8Array(Buffer.from(b64,'base64'));return ['RLE','HUF'].map(f=>{let r=M.encode(raw,f);return {bytes:Buffer.from(r.bytes).toString('base64'),roundtrip:M.equal(M.decode(r.bytes),raw),h:r.header,p:r.payload,b:r.bitCount}})})));"""
out=json.loads(subprocess.check_output(['node','-e',js,str(p/'model.js')],input=json.dumps([base64.b64encode(x).decode() for x in cases]),text=True))
for i,(raw,(R,H)) in enumerate(zip(cases,out)):
 for format,o in [('RLE',R),('HUF',H)]:
  expected,(h,payload,bits)=encode(raw,format);actual=base64.b64decode(o['bytes'])
  assert actual==expected and o['roundtrip'] and decode(actual)==raw
  assert (o['h'],o['p'],o['b'])==(h,payload,bits)
  if i<len(archive):
   row=archive[i];name='rle' if format=='RLE' else 'huf'
   assert (len(actual),h,payload)==(row[name],row[name+'Header'],row[name+'Payload'])
   if format=='HUF':assert bits==row['hufBits']
   assert row['verified']
# Corrupt structure, not semantic tampering; no checksum promised.
malformed=[b'bad',b'BAD!'+struct.pack('>I',0),b'DRL1'+struct.pack('>I',2)+bytes([0,5]),b'DRL1'+struct.pack('>I',2)+bytes([3,5]),b'DRL1'+struct.pack('>I',32769),encode(b'ABABA','HUF')[0][:-1]]
js2="const M=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(x=>{try{M.decode(new Uint8Array(Buffer.from(x,'base64')));return false}catch(e){return true}})));"
assert all(json.loads(subprocess.check_output(['node','-e',js2,str(p/'model.js'),json.dumps([base64.b64encode(x).decode() for x in malformed])],text=True)))
print('Independent heap Huffman + struct/RLE + prefix decoder:',len(archive),'archive groups,',len(cases)-len(archive),'extra cases (Unicode, NUL, all-byte, max32768, boundary runs),',len(cases)*2,'binary outputs byte-exact and reversible; 6 malformed structures rejected')
for k in ['runs','skew','uniform']:
 a=[x for x in archive if x['kind']==k]
 print(k,sum(x['n'] for x in a),sum(x['rle'] for x in a),sum(x['huf'] for x in a))
