import sqlite3,random,json,subprocess,collections
rng=random.Random(316);cases=[];expect=[]
for _ in range(130):
 n=rng.randrange(1,201);rows=[(i+1,rng.choice(['a','A','x-y','Q']),rng.choice([None,-2,-1,0,1,2]),rng.choice([None,-10000000,10000000,-1,0,3])) for i in range(n)]
 cases.append('\n'.join(','.join(str(x) if x is not None else 'NULL' for x in row[1:]) for row in rows))
 out=[]
 for part in sorted(set(row[1] for row in rows)):
  a=sorted([r for r in rows if r[1]==part],key=lambda r:(r[2] is not None,r[2] or 0,r[0]))
  def add(seq):
   z=[v[3] for v in seq if v[3] is not None];return sum(z) if z else None
  for i,(id,part,key,val) in enumerate(a):
   first=next(j for j,z in enumerate(a) if z[2]==key);last=max(j for j,z in enumerate(a) if z[2]==key)
   out.append(dict(id=id,part=part,key=key,value=val,rn=i+1,rank=first+1,dense=len({z[2] for z in a[:i+1]}),rows=add(a[:i+1]),range=add(a[:last+1])))
 # independently execute SQL only against private synthesized in-memory SQLite
 db=sqlite3.connect(':memory:');db.execute('create table t(id int, part text, k int, v int)');db.executemany('insert into t values(?,?,?,?)',rows)
 q=db.execute('select id,part,k,v,row_number() over(partition by part order by k,id),rank() over(partition by part order by k),dense_rank() over(partition by part order by k),sum(v) over(partition by part order by k,id rows unbounded preceding),sum(v) over(partition by part order by k range unbounded preceding) from t order by part,k,id').fetchall()
 assert q==[tuple(z[k] for k in ['id','part','key','value','rn','rank','dense','rows','range']) for z in out]
 db.close();expect.append(out)
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(s=>M.run(s))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
assert out==expect
print('PASS 130 datasets',sum(map(len,out)),'rows independent list peer semantics and actual SQLite window frames')
