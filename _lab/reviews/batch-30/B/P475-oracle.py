from pathlib import Path
import json,gzip,hashlib,struct,random,subprocess
p=Path('evidence/experiment.json.gz');raw=gzip.decompress(p.read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment.sha256').read_text().strip()
R=json.loads(raw)['samples'];assert len(R)==160
def units(s):
 b=s.encode('utf-16-le','surrogatepass');return list(struct.unpack('<'+'H'*(len(b)//2),b))
def scalars(U):
 i=0;out=[];replaced=0
 while i<len(U):
  a=U[i];n=1
  if 0xd800<=a<=0xdbff and i+1<len(U) and 0xdc00<=U[i+1]<=0xdfff:
   c=chr(0x10000+((a-0xd800)<<10)+(U[i+1]-0xdc00));n=2
  elif 0xd800<=a<=0xdfff:c='\ufffd';replaced+=1
  else:c=chr(a)
  out.append((n,list(c.encode('utf-8'))));i+=n
 return out,replaced
def concat(S):return [b for _,a in S for b in a]
def verify(z):
 U=units(z['text']);n=z['capacity'];S,repls=scalars(U);whole=concat(S)
 assert z['units']==len(U) and z['replaced']==repls and z['whole']==whole and z['decoded']==bytes(whole).decode()
 for mode in ['fixed','adaptive','naive']:
  r=z[mode];p=0;trace=[];payload=[];fallbacks=0
  if mode=='naive':
   while n and p<len(U):
    block=U[p:p+n];bs=concat(scalars(block)[0]);trace.append(dict(offset=p,read=len(block),written=len(bs),bytes=bs));payload+=bs;p+=len(block)
  else:
   def call(cap,fb):
    nonlocal p
    read=0;b=[]
    for k,x in scalars(U[p:])[0]:
     if len(x)+len(b)>cap:break
     read+=k;b+=x
    trace.append(dict(offset=p,capacity=cap,read=read,written=len(b),spare=cap-len(b),remaining=len(U)-p-read,fallback=fb,bytes=b,tail=[165]*(cap-len(b))))
    payload.extend(b);p+=read;return read
   while p<len(U):
    if not call(n,False):
     if mode=='fixed':break
     fallbacks+=1;assert call(4,True)>0
  assert r['trace']==trace and r['bytes']==payload and r['read']==p and r['complete']==(p==len(U)) and r['blocked']==(p<len(U))
  assert r['decoded']==bytes(payload).decode() and r['prefix']==(payload==whole[:len(payload)]) and r['exact']==(payload==whole and p==len(U))
  if mode!='naive':assert r['fallbacks']==fallbacks
for r in R:verify(r)
rng=random.Random(475);pool=['a','\r','\n','\u0000','é','雪','\ud800','\ud801','\udc00','\udfff','🌿','👩\u200d🔧','\ufeff','\ufffd']
cs=[[''.join(rng.choices(pool,k=rng.randrange(0,30))),rng.randrange(0,65)]for i in range(80)]
cs += [['🌿'*512,1],['\ud800'*1024,0],['A'*1024,64],['\ud800\udc00'*512,3],['\ufeff',2],['',0]]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>m.compare(...a))))"
O=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs).encode()))
for r in O:verify(r)
print('PASS 160 archived native buffer traces and 86 fresh random/max code-unit cases, independent UTF16 code-unit scalarization, exact UTF8 bytes, complete read/written/tail and fallback/block/naive traces')
