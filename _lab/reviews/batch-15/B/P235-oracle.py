import unicodedata as u,json,subprocess,random
r=json.load(open('evidence/experiment.json'))
forms=['exact','NFC','NFD','NFKC']
assert len(r['rows'])==84
def key(s,f):return s if f=='exact' else u.normalize(f,s)
allrows=[]
for x in r['rows']:
 a,b=x['left'],x['right'];allrows.extend([a,b])
 assert x['rel']=={f:key(a,f)==key(b,f) for f in forms}
def audit(rows,q):
 d={}
 for f in forms:
  m={}
  for i,s in enumerate(rows,1):m.setdefault(key(s,f),[]).append(i)
  d[f]=(len(m),[a for a in m.values() if len(a)>1],m.get(key(q,f),[]))
 return {k:{f:d[f][i] for f in forms} for i,k in enumerate(['unique','groups','matches'])}
a=audit(allrows,'')
assert a['unique']==r['summary'] and {f:len(a['groups'][f]) for f in forms}==r['groups']
rng=random.Random(235)
words=['é','e\u0301','\u00A0',' ','A','a','Å','A\u030a','①','1','ｶ','カ','𝔄','가','가','ﬁ','fi','✈','✈️','x','']
cases=[]
for _ in range(80):
 rows=[rng.choice(words)+rng.choice(words) for i in range(rng.randrange(0,60))]
 q=rng.choice(rows) if rows else rng.choice(words);cases.append([rows,q])
cases.append([['x'*2000]*200,'x'*2000])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.audit(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
assert out==[audit(*x) for x in cases]
print('PASS all84 pairs/168records and 81 independent additional Unicode queries incl max rows/units, four exact normalized grouping/match modes')
