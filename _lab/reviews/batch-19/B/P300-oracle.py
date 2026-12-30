import sqlite3,json,subprocess,itertools,random
ops=['AND','OR','NOT','=','IS NULL','IS NOT NULL','<>'];cases=list(itertools.product(ops,[None,0,1],[None,0,1]))
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>{let v=M.eval(...x);return [v,M.where(v)]})))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
db=sqlite3.connect(':memory:')
for (op,a,b),(v,w) in zip(cases,out):
 if op=='NOT':expr='NOT :a'
 elif op.startswith('IS '):expr=':a '+op
 else:expr=':a '+op+' :b'
 p={'a':a,'b':b};e=db.execute('SELECT '+expr,p).fetchone()[0];ret=bool(db.execute('SELECT 1 WHERE '+expr,p).fetchall())
 assert (v,w)==(e,ret)
 # independent set semantics for boolean AND/OR/NOT (undefined carries both possibilities)
 if op in ['AND','OR','NOT']:
  A={False,True} if a is None else {bool(a)};B={False,True} if b is None else {bool(b)}
  possible={not x for x in A} if op=='NOT' else {x and y if op=='AND' else x or y for x in A for y in B}
  assert v==(int(next(iter(possible))) if len(possible)==1 else None)
print('PASS all 63 fixed SQLite parameterized predicates and WHERE semantics + independent set algebra Kleene Boolean')
