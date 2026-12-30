import sqlite3,random,json,subprocess
from pathlib import Path
p=Path(__file__).parent
rng=random.Random(72);samples=[([],[]),([None,None],[None]),([1,1,2],[1,3,3])]
for i in range(64):samples.append(([rng.choice([None,-1,0,1,2]) for _ in range(rng.randrange(25))],[rng.choice([None,-1,0,1,2]) for _ in range(rng.randrange(25))]))
to=lambda x:','.join('NULL' if v is None else str(v) for v in x)
rows=[[to(a),to(b)] for a,b in samples]
out=json.loads(subprocess.check_output(['node','-e',"const S=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(([a,b])=>S.run(a,b))))"],cwd=p,input=json.dumps(rows),text=True))
con=sqlite3.connect(':memory:')
con.execute('create table a(v int)');con.execute('create table b(v int)')
canon=lambda x:sorted(x,key=lambda v:(v is None,v or 0))
for (a,b),r in zip(samples,out):
 con.execute('delete from a');con.execute('delete from b');con.executemany('insert into a values(?)',[(x,) for x in a]);con.executemany('insert into b values(?)',[(x,) for x in b])
 for op,key in [('UNION','Union'),('INTERSECT','Intersect'),('EXCEPT','Except')]:
  ref=[x[0] for x in con.execute('select v from a '+op+' select v from b')]
  assert canon(ref)==r['set'+key]
  # tag duplicate occurrence by ROW_NUMBER; true set op on (value, occurrence) emulates bags
  if op=='UNION':sql='select v from a UNION ALL select v from b'
  else:sql='select v from (select v,row_number() over(partition by v) n from a '+op+' select v,row_number() over(partition by v) n from b)'
  ref=[x[0] for x in con.execute(sql)]
  assert canon(ref)==r['all'+key],(a,b,key,ref,r)
print(f'PASS {len(rows)} datasets × 6 actual SQLite set operations; ALL emulated via occurrence tags (not claimed native syntax)')
