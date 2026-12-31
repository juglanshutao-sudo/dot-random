from pathlib import Path
import sys,hashlib,json,subprocess,random,os,math
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def code(words,k):
 a=sorted(w.encode('utf8') for w in words);data=bytearray();offset=[];rows=[]
 for i,w in enumerate(a):
  L=0
  if i%k==0:offset.append(len(data))
  else:
   # compare common prefix using os.path.commonprefix on bytes; no per-codepoint normalization
   L=len(os.path.commonprefix([w,a[i-1]]))
  data.extend(bytes([L,len(w)-L])+w[L:]);rows.append(dict(word=w.decode(),p=L,s=len(w)-L,len=len(w)))
 costs=[i%k+1 for i in range(len(a))]
 return dict(bytes=list(data),offsets=offset,rows=rows,direct=sum(len(w)+5 for w in a),compressed=len(data)+4*len(offset),reads=[dict(word=w.decode(),reads=c) for w,c in zip(a,costs)])
rng=random.Random(618);cases=[]
fixed=['α','ά','🐱','🐈','🇨🇳','测验','测试','测试机','e\u0301','é','\ufeffa','a','a'*255,'😀'*63+'x']
for k in [1,2,3,4,7,16,64]:cases.append([fixed,k])
alphabet=list('abcde工控温压测试αβ😅😆🌾⚙é')
for i in range(95):
 words=set()
 while len(words)<rng.randint(5,50):words.add(''.join(rng.choice(alphabet) for _ in range(rng.randint(1,14))))
 cases.append([sorted(words),rng.randint(1,64)])
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([a,k])=>{let z=m.encode(a,k);return {bytes:[...z.bytes],offsets:z.offsets,rows:z.rows,direct:z.direct,compressed:z.compressed,reads:z.rows.map((_,i)=>m.access(z,i))}})))"
for i in range(0,len(cases),30):
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cases[i:i+30],ensure_ascii=False)]))
 for (w,k),v in zip(cases[i:i+30],out):assert code(w,k)==v,(w,k)
print(len(cases),'fresh byte-exact encoding cases with partial multibyte prefix, BOM, NFC/NFD distinct, max bytes, all random access')
def base36(x):
 s='';r='0123456789abcdefghijklmnopqrstuvwxyz'
 while x:x,y=divmod(x,36);s=r[y]+s
 return s or '0'
seed=90217;archive=[]
for typ in ['shared','random','short']:
 w=[]
 for i in range(100 if typ=='short' else 128):
  if typ=='short':w.append(chr(i+33))
  else:
   seed=(seed*1664525+1013904223)&0xffffffff
   w.append(('工厂/prod/department/controller/' if typ=='shared' else '')+base36(seed)+'-'+base36(i))
 for k in [1,4,16,64]:
  o=code(w,k);costs=[x['reads'] for x in o['reads']]
  archive.append(f"{typ} {k} {o['direct']} {o['compressed']} {sum(costs)/len(w):.3f} {max(costs)}")
assert archive==(p/'evidence/experiment.log').read_text().strip().splitlines()
print('12 archived strata independently regenerated, actual bytes and all read counts; block1 expansion')
