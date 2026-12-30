import json,sys,gzip,hashlib,subprocess
from pathlib import Path
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest() in (p/'evidence/experiment-original.sha256').read_text();rows=json.loads(raw)
def sample(r):
 s=r['seed'];out=[]
 def draw():
  nonlocal s
  s=(s*1664525+1013904223)%2**32;return s
 for i in range(r['n']):
  a,b,c=draw(),draw(),draw();k=r['profile']
  out.append([a%48-24,b,None if c%2==0 else True]if k=='numbers'else dict(name=['中','alpha','🙂','记录'][a%4],note='样本'+format(b,'x'),ok=c%2==0)if k=='text'else dict(id=i,v=[a%100-50,None if b%3==0 else b,'组'+str(c%8)],flag=c%2==0))
 assert out==r['data']
def head(t,n):
 if n<24:return bytes([32*t+n])
 length=next(k for k in [1,2,4,8]if n<256**k);return bytes([32*t+{1:24,2:25,4:26,8:27}[length]])+n.to_bytes(length,'big')
def enc(v):
 if v is None:return b'\xf6'
 if isinstance(v,bool):return b'\xf5'if v else b'\xf4'
 if isinstance(v,int):return head(0,v)if v>=0 else head(1,-v-1)
 if isinstance(v,str):a=v.encode();return head(3,len(a))+a
 if isinstance(v,list):return head(4,len(v))+b''.join(map(enc,v))
 if isinstance(v,dict):return head(5,len(v))+b''.join(enc(k)+enc(x)for k,x in v.items())
 raise TypeError(v)
def dec(data):
 i=0
 def pop(n):
  nonlocal i
  if i+n>len(data):raise ValueError('truncated')
  out=data[i:i+n];i+=n;return out
 def node():
  t,a=divmod(pop(1)[0],32)
  if t==7:return {20:False,21:True,22:None}[a]
  n=a if a<24 else int.from_bytes(pop({24:1,25:2,26:4,27:8}[a]),'big')
  if a>=24:assert n>={24:24,25:256,26:65536,27:4294967296}[a]
  if t==0:return n
  if t==1:return -1-n
  if t==3:return pop(n).decode()
  if t==4:return [node()for _ in range(n)]
  if t==5:
   x={}
   for _ in range(n):
    k=node();assert k not in x;x[k]=node()
   return x
  raise ValueError('unsupported')
 x=node();assert i==len(data);return x
for r in rows:
 sample(r);b=bytes(r['bytes']);assert enc(r['data'])==b and dec(b)==r['data'] and len(b)==r['cborBytes']
 assert len(json.dumps(r['data'],ensure_ascii=False,separators=(',',':')).encode())==r['jsonBytes']
assert len(rows)==108
extra=[[-9007199254740991,-4294967297,-65537,-257,-25,-24,-1,0,23,24,255,256,65535,65536,4294967295,4294967296,9007199254740991],['\ufeff','🙂','中','\u0000',True,False,None],{},[],{'__proto__':1,'constructor':2,'x':[]}]
(p/'a-inputs.json').write_text(json.dumps(extra,ensure_ascii=False))
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(require('./a-inputs.json').map(v=>{let b=M.encode(v);return{b,d:M.decode(b)}})))"],cwd=p))
for r,v in zip(data,extra):assert r['d']==v and bytes(r['b'])==enc(v) and dec(bytes(r['b']))==v
print(len(rows),'raw+',len(extra),'boundaries, independent RFC shortest head & strict unpack bytes, all108 CBOR smaller PASS')
budget=json.loads(subprocess.check_output(['node','-e',"""const C=require('./model'); let a=Array(29).fill('a'.repeat(10000)); let outcomes=[];for(let n of [9907,9908,9909,10000]){let v=[...a,'b'.repeat(n)];try{let b=C.encode(v);outcomes.push([b.length,JSON.stringify(C.decode(b))===JSON.stringify(v)])}catch(e){outcomes.push(['reject',e.message])}}console.log(JSON.stringify(outcomes));"""],cwd=p))
assert budget[0]==[299999,True] and budget[1]==[300000,True] and all(z[0]=='reject' for z in budget[2:]),budget
print('fixed encode/decode global budget exact 299999/300000 roundtrip, 300001/300092 reject PASS')
