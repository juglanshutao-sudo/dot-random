from pathlib import Path
import csv,json,gzip,io,hashlib,collections,random,subprocess
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment.sha256').read_text().strip()
R=json.loads(raw)['samples'];assert len(R)==108
pool={'plain':['sample','record','value','abc','data','x','label'],'quoted':['a,b','"quote"','first\nsecond','a\r\nb','','x,y,z','""'],'mixed':['汉字','東京','🌿','café','a,b','"示例"','雪\n山','','index','a\r\nb']}
seen=set();deltas=collections.defaultdict(list)
def verify(a,z):
 assert list(csv.reader(io.StringIO(z['csv'],newline=''),strict=True))==json.loads(z['json'])==a
 expected=2*len(a)+sum(len(r)-1 for r in a)+sum(len(s.encode('utf-8'))+(2+s.count('"') if not s or any(c in s for c in ',\r\n"') else 0) for r in a for s in r)
 assert z['csvBytes']==len(z['csv'].encode('utf-8'))==expected
 assert z['jsonBytes']==len(z['json'].encode('utf-8'))==len(json.dumps(a,separators=(',',':'),ensure_ascii=False).encode('utf-8'))
for z in R:
 key=tuple(z[k] for k in ('kind','rows','cols','seed'));kind,n,m,s=key
 assert key not in seen;seen.add(key)
 a=[]
 for i in range(n):
  row=[]
  for j in range(m):
   s=(1664525*s+1013904223)%2**32
   row.append(pool[kind][s*len(pool[kind])//2**32])
  a.append(row)
 assert z['table']==a
 verify(a,z)
 deltas[kind].append(z['csvBytes']-z['jsonBytes'])
assert len(seen)==108
rng=random.Random(443)
alphabet=['a',' ','"','\n','\r','汉','🌿','😀','é',',','~','\u2028','\u2029','𠮷']
a=[[[ ''.join(rng.choices(alphabet,k=rng.randrange(0,25))) for j in range(m)] for i in range(n)] for n,m in [(1,1),(3,1),(5,5),(7,8),(200,8)] for k in range(8)]
# Includes maximum valid string-unit limits with multi-byte Unicode.
a += [[['汉'*500,'😀'*250,'"'*500,'\r\n'*250]], [[''],[''],['']],[['\r'],['\n'],['\r\n']]]
code="const m=require('./model.js');const x=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(x.map(a=>m.compare(a))));"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(a).encode()))
for x,z in zip(a,out):verify(x,z)
for k,v in deltas.items():print(k,len(v),sum(x<0 for x in v),sum(x>0 for x in v),sum(x==0 for x in v),min(v),max(v))
print('PASS 108 regenerated seed tables, strict CSV/JSON Python decoding, independently calculated UTF-8 quote/CRLF overhead and compact JSON, plus',len(a),'new stress tables')
