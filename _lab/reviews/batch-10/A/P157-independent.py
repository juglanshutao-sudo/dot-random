import sys,json,subprocess,random,struct
from pathlib import Path
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text());assert len(arc)==120
def generate(seed,n,k):
 out=[]
 for i in range(n):
  seed=(1664525*seed+1013904223)%2**32
  if k=='stable':v=100000+seed*21//2**32-10
  elif k=='trend':v=10000+i*17+seed*7//2**32
  else:v=-64+seed*3//2**32 if i%2 else 63-seed*3//2**32
  out.append(v)
 return out
def encode(a,mode):
 out=bytearray((b'ZZV1' if mode=='raw' else b'DZV1')+struct.pack('<I',len(a)))
 prev=0
 for i,v in enumerate(a):
  d=v-prev if mode=='delta' else v;prev=v
  u=2*abs(d)-(d<0);parts=[]
  while True:
   u,r=divmod(u,128);parts.append(r)
   if not u:break
  out.extend([v|128 for v in parts[:-1]]+[parts[-1]])
 return bytes(out)
def decode(b):
 b=bytes(b);assert b[:4] in (b'ZZV1',b'DZV1');n=struct.unpack('<I',b[4:8])[0]
 a=[];i=8
 for _ in range(n):
  u=0
  for shift in range(0,35,7):
   c=b[i];i+=1;u|=(c&127)<<shift
   if c<128:break
  else:raise ValueError('long')
  d=(u//2) if not u&1 else -(u//2)-1
  a.append(d+(a[-1] if a and b[:4]==b'DZV1' else 0))
 assert i==len(b);return a
for row in arc:
 a=generate(row['seed'],row['n'],row['type']);assert a==row['input']
 for mode in ['raw','delta']:
  data=encode(a,mode);assert list(data)==row[mode] and decode(data)==a and len(data)==row[mode+'Bytes']
for k in ['stable','trend','jump']:
 r=[x for x in arc if x['type']==k];print(k,len(r),sum(x['rawBytes'] for x in r),sum(x['deltaBytes'] for x in r))
r=random.Random(771);lo=-2**31;hi=2**31-1
cases=[[],[lo],[hi],[lo,hi,lo,hi],[0,-1,1,-64,63,-65,64,-8192,8191,-8193,8192],list(range(-10,10)),[r.randint(lo,hi) for _ in range(20000)]]+[[r.randint(lo,hi) for _ in range(r.randrange(1,100))] for q in range(20)]
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>['raw','delta'].map(k=>{let b=m.encode(x,k);return {b:[...b],decoded:m.decode(b)}}))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for a,d in zip(cases,out):
 for k,x in zip(['raw','delta'],d):
  b=encode(a,k);assert list(b)==x['b'] and x['decoded']==a==decode(b)
# Independent malformed cases explicitly expected to throw.
head=b'ZZV1'+struct.pack('<I',1)
mal=[b'',b'ZZV1'+struct.pack('<I',20001),head,head+b'\x80\x00',head+b'\x80'*5+b'\x00',head+b'\x00\x00',head+b'\xff\xff\xff\xff\x1f',b'DZV1'+struct.pack('<I',2)+encode([hi],'raw')[8:]+b'\x02']
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>{try{m.decode(Uint8Array.from(x));return false}catch(e){return true}})))"
assert all(json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps([list(x) for x in mal]).encode())))
print('120 archived arrays ×2 exact byte sequences,',len(cases),'extra including full-range delta/20000 values, 8 malformed reject')
