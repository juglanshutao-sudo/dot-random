import random,json,subprocess,re
rng=random.Random(17);cases=[b'',b'\xef\xbb\xbf',b'a',b'\n',b'\r\n',b'\r',b'\xef\xbb\xbf\r\n',b'a\xff']
for i in range(130):
 lines=[''.join(rng.choices(['a','猫','🐈',' ','\t','\ufeff'],k=rng.randrange(20)))for _ in range(rng.randrange(1,70))]
 b=(b'\xef\xbb\xbf'if rng.random()<.3 else b'')+b''.join(s.encode()+ (rng.choice([b'\r\n',b'\r',b'\n']) if j<len(lines)-1 or rng.random()<.6 else b'')for j,s in enumerate(lines));cases.append(b)
bad=[b'\x00',b'\x7f',b'\xc0\x80',b'\xed\xa0\x80',b'\xff\xfeA\x00',b'\xf0\x9f',b'\x01']
cases+=bad
def expected(b):
 try:b.decode('utf-8','strict')
 except UnicodeDecodeError:return None
 if any((x<32 and x not in (9,10,13))or x==127 for x in b):return None
 bom=b.startswith(b'\xef\xbb\xbf');data=b[3:]if bom else b
 rx=re.compile(b'\r\n|\r|\n');start=0;lines=[];cnt=dict(CRLF=0,CR=0,LF=0)
 for m in rx.finditer(data):
  line=data[start:m.start()];kind={b'\r\n':'CRLF',b'\r':'CR',b'\n':'LF'}[m.group()];cnt[kind]+=1;lines.append((line,kind));start=m.end()
 if start<len(data):lines.append((data[start:],'EOF'))
 trailer=[len(line)-len(line.rstrip(b' \t'))for line,k in lines]
 # model truncates JS UTF16 at 180 units; generated strings below this boundary.
 p=[dict(line=i+1,text=line.decode('utf8'),truncated=False,kind=kind,trailing=trailer[i])for i,(line,kind)in enumerate(lines[:60])]
 return dict(bytes=len(b),bom=bom,counts=cnt,lines=len(lines),trailingLines=sum(x>0 for x in trailer),trailingBytes=sum(trailer),finalNewline=bool(data and data[-1:]in (b'\n',b'\r')),preview=p)
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(x=>{try{let b=Uint8Array.from(x);return [M.analyze(b),...['LF','CRLF','CR'].map(k=>[...M.convert(b,k)])]}catch(e){return null}})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps([list(x)for x in cases]),text=True,check=True,capture_output=True).stdout)
for b,r in zip(cases,o):
 e=expected(b)
 if e is None:assert r is None;continue
 assert r[0]==e,(b,r[0],e)
 for t,z in zip([b'\n',b'\r\n',b'\r'],r[1:]):assert bytes(z)==re.sub(b'\r\n|\r|\n',t,b)
print(len(cases),'raw UTF8/BOM, CR/LF/CRLF, trailing tabs/spaces, final newline and 3 byte-exact conversions; malformed bytes rejected')
