import sys,json,subprocess,unicodedata as U,collections
from pathlib import Path
p=Path(sys.argv[1]).resolve();forms=['exact','NFC','NFD','NFKC']
def key(s,f):return s if f=='exact' else U.normalize(f,s)
def audit(rows,query):
 out={k:{} for k in ['unique','groups','matches']}
 for f in forms:
  groups=collections.defaultdict(list);q=key(query,f)
  for i,s in enumerate(rows,1):groups[key(s,f)].append(i)
  out['unique'][f]=len(groups);out['groups'][f]=[v for v in groups.values() if len(v)>1];out['matches'][f]=groups.get(q,[])
 return out
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive['rows'])==84;allrows=[]
for row in archive['rows']:
 assert row['rel']=={f:key(row['left'],f)==key(row['right'],f) for f in forms}
 allrows.extend([row['left'],row['right']])
out=audit(allrows,'');assert archive['summary']==out['unique'] and archive['groups']=={f:len(out['groups'][f]) for f in forms}
extra=[(['',' ','\u00a0','\u202f','\u200b'],' '),(['A','a','Å','A\u030a','Å'],'Å'),(['\u1100\u1161\u11a8','각','가'],'각'),(['✈','✈️','🧑‍💻','🧑💻'],'✈'),(['\u0344','\u0308\u0301','q\u0315\u0300','q\u0300\u0315'],'\u0344'),(['①','１','1','Ⅰ','I','ﬃ','ffi'],'1'),(['😀'*1000,'😀'*999,'x'],'😀'*1000),(['é' if i%2 else 'e\u0301' for i in range(200)],'é'),([str(i%100) for i in range(200)],'99'),([],''),(['',''],'')]
# Verify every archive record separately as query, not merely pair equivalence.
cases=[[allrows,s] for s in allrows]+[list(a) for a in extra]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.audit(...a))))"
actual=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for (a,q),v in zip(cases,actual):assert v==audit(a,q)
# Isolated surrogate, max UTF16 count, >200 rows invalid. JSON ascii escape passes lone surrogate safely.
bad=[[[chr(0xd800)],''],[['x'],chr(0xdfff)],[['😀'*1001],''],[['a']*201,''],[['x'],'a'*2001]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>{try{M.audit(...a);return false}catch(e){return true}})))"
assert all(json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(bad))))
print('84 archived pairs, 168 full corpus queries +',len(extra),'boundary audits; Unicode',U.unidata_version,'same four forms exact, 5 invalid boundaries rejected')
