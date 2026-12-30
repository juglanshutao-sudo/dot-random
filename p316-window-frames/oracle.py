import random,json,subprocess,sqlite3
from pathlib import Path
p=Path(__file__).parent
rng=random.Random(29)
cases=['a,1,3\na,1,4\na,2,5','a,NULL,NULL\na,NULL,NULL\na,1,-3\nb,NULL,NULL']
for i in range(40):
 cases.append('\n'.join(','.join([rng.choice(['a','b','z','A']),str(rng.choice(['NULL',-2,0,0,1,3])),str(rng.choice(['NULL',-10000000,0,7,10000000]))]) for _ in range(rng.randint(1,35))))
res=json.loads(subprocess.check_output(['node','-e',"const W=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(s=>W.run(s))))"],cwd=p,input=json.dumps(cases),text=True))
con=sqlite3.connect(':memory:');count=0
for src,rows in zip(cases,res):
 con.execute('DROP TABLE IF EXISTS t');con.execute('CREATE TABLE t(id INT, part TEXT, key INT, val INT)')
 tuples=[]
 for i,line in enumerate(src.splitlines(),1):
  part,key,val=line.split(',');tuples.append((i,part,None if key=='NULL' else int(key),None if val=='NULL' else int(val)))
 con.executemany('INSERT INTO t VALUES(?,?,?,?)',tuples)
 sql="""SELECT id,part,key,val,ROW_NUMBER() OVER(PARTITION BY part ORDER BY key ASC NULLS FIRST,id),RANK() OVER(PARTITION BY part ORDER BY key ASC NULLS FIRST),DENSE_RANK() OVER(PARTITION BY part ORDER BY key ASC NULLS FIRST),SUM(val) OVER(PARTITION BY part ORDER BY key ASC NULLS FIRST,id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW),SUM(val) OVER(PARTITION BY part ORDER BY key ASC NULLS FIRST RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) FROM t ORDER BY part,key ASC NULLS FIRST,id"""
 ref=con.execute(sql).fetchall()
 actual=[tuple(x[k] for k in ['id','part','key','value','rn','rank','dense','rows','range']) for x in rows]
 assert actual==ref,(src,actual,ref)
 count+=len(ref)
print(f'PASS {len(cases)} actual sqlite3 synthetic datasets, {count} rows × 5 window outputs exact')
