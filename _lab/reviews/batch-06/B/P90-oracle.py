import random,subprocess,json
rng=random.Random(519);modes={'utf8':'utf-8','le':'utf-16-le','be':'utf-16-be'}
texts=['','A','猫','🐈','\u0000\ufeff','\u0301','\U0010ffff','\ud7ff\ue000\U00010000','👩‍🔬']
for i in range(150):
 cps=[rng.randrange(0x110000)for _ in range(rng.randrange(1,20))]
 texts.append(''.join(chr(x)for x in cps if not 0xd800<=x<=0xdfff))
cases=[];expected=[]
for t in texts:
 for k,c in modes.items():
  bs=t.encode(c);off=0;g=[]
  for ch in t:
   a=list(ch.encode(c));g.append(dict(offset=off,cp=ord(ch),bytes=a,ch=ch));off+=len(a)
  expected.append(dict(text=t,bytes=list(bs),groups=g));cases.append(dict(t=t,k=k,b=list(bs)))
# independently generate invalid UTF byte sequences and use Python strict codec as classifier.
bad=[]
for k,c in modes.items():
 for i in range(700):
  b=bytes(rng.randrange(256)for _ in range(rng.randrange(1,9)))
  try:t=b.decode(c)
  except UnicodeDecodeError:t=None
  bad.append([k,list(b),t])
# known invalid UTF8 overlong/too high, surrogate, lead, truncated
for b in ['c080','e08080','eda080','f4908080','80','f09f','f880808080','ff']:
 bad.append(['utf8',list(bytes.fromhex(b)),None])
js="""const M=require('./model');let [r,b]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([r.map(p=>[M.encode(p.t,p.k),M.decode(p.b,p.k)]),b.map(([k,bs])=>{try{return M.decode(bs,k).text}catch{return null}})]))"""
o,d=json.loads(subprocess.run(['node','-e',js],input=json.dumps([cases,bad]),text=True,capture_output=True,check=True).stdout)
for out,e in zip(o,expected):assert out==[e,e],(out,e)
assert d==[x[2]for x in bad],next(((a,b)for a,b in zip(d,bad)if a!=b[2]),None)
print(len(cases),'encoding/decoding groups exact Python encoding and',len(bad),'random/known malformed strict byte classifications passed')
