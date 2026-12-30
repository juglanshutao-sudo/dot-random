import json,random,subprocess
S=[('PNG','89504e470d0a1a0a',['png']),('JPEG','ffd8ff',['jpg','jpeg','jpe']),('GIF','474946383761',['gif']),('GIF','474946383961',['gif']),('PDF','255044462d',['pdf']),('ZIP 家族','504b0304',['zip','docx','xlsx','pptx','odt','ods','odp','epub','jar','apk']),('ZIP 家族','504b0506',['zip','docx','xlsx','pptx','odt','ods','odp','epub','jar','apk']),('GZIP','1f8b08',['gz','tgz']),('WAVE','52494646????????57415645',['wav','wave']),('WebP','52494646????????57454250',['webp'])]
spec=[(n,[None if h=='??' else int(h,16)for h in [s[i:i+2]for i in range(0,len(s),2)]],ext)for n,s,ext in S]
rng=random.Random(47);cases=[]
for name,p,ext in spec:
 for k in range(len(p)+1):
  b=[x if x is not None else rng.randrange(256)for x in p[:k]]
  for f in ['',f'SAMPLE.{ext[0].upper()}','wrong.bin']:cases.append([b,f])
 for j in range(3):
  b=[x if x is not None else rng.randrange(256)for x in p]+[rng.randrange(256)for _ in range(100)];cases.append([b,'file.'+ext[0]])
for i in range(100):cases.append([[rng.randrange(256)for _ in range(rng.randrange(100))],'name.png'])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([b,f])=>M.scan(Uint8Array.from(b),f))))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (b,f),r in zip(cases,o):
 b=b[:64];complete=[];partial=[]
 for name,p,ext in spec:
  if b and all(x is None or x==y for x,y in zip(p,b)):
   if len(b)>=len(p):complete.append((name,p,ext))
   else:partial.append(name)
 if complete:
  name,p,ext=complete[0];extension='未知'if not f or '.'not in f else '相符'if f.rsplit('.',1)[1].lower()in ext else '差异'
  e=dict(name=name,partial=list(dict.fromkeys(partial)),extension=extension,bytes=b,headLength=len(p))
 else:e=dict(name=None,partial=list(dict.fromkeys(partial)),extension='未知',bytes=b,headLength=0)
 assert r==e,(b,f,r,e)
print(len(cases),'synthetic signature-prefix/wildcard/full/truncated/unknown byte fixtures, exact extension comparison & 64-byte head limit')
