import sqlite3,subprocess,json
from pathlib import Path
root=Path(__file__).parent
rows=json.loads(subprocess.check_output(['node','-e',"""const S=require('./model.js');console.log(JSON.stringify(S.ops.flatMap(op=>[0,1,null].flatMap(a=>[0,1,null].map(b=>({op,a,b,v:S.eval(op,a,b),keep:S.where(S.eval(op,a,b))}))))))"""],cwd=root))
con=sqlite3.connect(':memory:')
sql={'AND':'a AND b','OR':'a OR b','NOT':'NOT a','=':'a=b','<>':'a<>b','IS NULL':'a IS NULL','IS NOT NULL':'a IS NOT NULL'}
for r in rows:
 expr=sql[r['op']]
 args=(r['a'],r['b']);v=con.execute('WITH x(a,b) AS (VALUES (?,?)) SELECT '+expr+' FROM x',args).fetchone()[0]
 keep=con.execute('WITH x(a,b) AS (VALUES (?,?)) SELECT 1 FROM x WHERE '+expr,args).fetchone() is not None
 assert v==r['v'] and keep==r['keep'],r
print('PASS 63 actual sqlite3 expressions + 63 WHERE selections, parameter-only values in memory')
