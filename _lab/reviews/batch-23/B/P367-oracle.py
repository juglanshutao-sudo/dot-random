import json,random,subprocess
r=random.Random(900);Q=[[2,128,[0,4,8,0]], [32,128,list(range(128))], [2,1,[1,2,3,4]]]
for i in range(140):
 n=r.randrange(2,33);Q.append([n,r.randrange(1,129),[r.randrange(n*n*4) for j in range(r.randrange(129))]])
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(...x))))"],input=json.dumps(Q).encode()))
for (n,cap,keys),z in zip(Q,R):
 table={}; inserted=set()
 for key,res in zip(keys,z['results']):
  assert res['key']==key
  if key in inserted:
   assert res['status']=='duplicate' and not res['trace'];continue
  test=table.copy();k=key;side=0
  for j,t in enumerate(res['trace']):
   addr=(side,(k%n if side==0 else k//n%n));old=test.get(addr)
   assert t=={'side':side,'idx':addr[1],'key':k,'evicted':old}
   test[addr]=k;k=old;side=1-side
   if old is None:break
  assert len(res['trace'])<=cap
  if k is None:
   assert res['status']=='inserted';table=test;inserted.add(key)
  else:assert res['status']=='failed' and len(res['trace'])==cap
  assert len(table)==len(inserted) and set(table.values())==inserted
 assert z['tables']==[[table.get((side,j)) for j in range(n)] for side in [0,1]]
print('PASS 143 independent dictionary displacement replay, address/hash, bounded failure rollback, duplicates and key preservation')
