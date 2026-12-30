import struct,json,random,subprocess
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text());assert len(rows)==120
def encode(a,mode):
 vals=[x-a[i-1]if mode=='delta'and i else x for i,x in enumerate(a)]
 b=bytearray(b'ZZV1'if mode=='raw'else b'DZV1');b.extend(struct.pack('<I',len(a)))
 for v in vals:
  z=2*abs(v)-(v<0)
  while z.bit_length()>7:b.append((z&127)|128);z>>=7
  b.append(z)
 return list(b)
def decode(b):
 mode='delta'if b[0]==68 else 'raw';n=struct.unpack('<I',bytes(b[4:8]))[0];a=[];x=0;shift=0
 for c in b[8:]:
  x|=(c&127)<<shift
  if c&128:shift+=7;continue
  v=-(x//2)-1 if x&1 else x//2
  if mode=='delta'and a:v+=a[-1]
  a.append(v);x=shift=0
 assert len(a)==n
 return a
for r in rows:
 for k in ['raw','delta']:
  assert r[k]==encode(r['input'],k)and r[k+'Bytes']==len(r[k]) and decode(r[k])==r['input']
rng=random.Random(35);cases=[[],[0],[-1,1],[-2**31,2**31-1,-2**31,0,2**31-1],[-65,-64,-63,63,64,65]]
for i in range(100):cases.append([rng.randrange(-2**31,2**31)for _ in range(rng.randrange(1,100))])
bad=[[],list(b'BAD!'+struct.pack('<I',0)),list(b'ZZV1'+struct.pack('<I',1)),list(b'ZZV1'+struct.pack('<I',1)+b'\x80\x00'),list(b'ZZV1'+struct.pack('<I',1)+b'\xff\xff\xff\xff\xff\x01'),list(b'ZZV1'+struct.pack('<I',0)+b'\x00'),list(b'ZZV1'+struct.pack('<I',20001)),list(b'ZZV1'+struct.pack('<I',1)+bytes([0x80,0x80,0x80,0x80,0x10]))]
js="""const M=require('./model');let [a,b]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([a.map(x=>['raw','delta'].map(k=>{let b=M.encode(x,k);return [[...b],M.decode(b)]})),b.map(x=>{try{M.decode(Uint8Array.from(x));return true}catch{return false}})]))"""
o,z=json.loads(subprocess.run(['node','-e',js],input=json.dumps([cases,bad]),text=True,check=True,capture_output=True).stdout)
for a,r in zip(cases,o):
 for k,(b,v)in zip(['raw','delta'],r):assert b==encode(a,k)and v==a
assert z==[False]*len(bad),z
print(len(rows),'raw workloads x two modes,',len(cases),'int32 edge+random arrays byte-for-byte independent Python ZigZag/base128 serialization, malformed eight rejected')
