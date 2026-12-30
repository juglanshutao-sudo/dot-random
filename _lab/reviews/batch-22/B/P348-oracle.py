from collections import Counter
import random,json,subprocess
r=random.Random(78);Q=[([],[]),([None]*200,[None]*200),([10000000]*200,[-10000000]*200),([0],[-0])]
Q += [([r.choice([None,-10000000,10000000,*range(-7,8)]) for i in range(r.randrange(201))],[r.choice([None,-10000000,10000000,*range(-7,8)]) for i in range(r.randrange(201))]) for j in range(180)]
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(a=>M.run(...a))))"],input=json.dumps([[' , '.join('NULL' if x is None else str(x) for x in a) for a in q] for q in Q]).encode()))
total=0
for (A,B),z in zip(Q,R):
 a=Counter(A);b=Counter(B);sa=set(A);sb=set(B)
 for k,v in [('allUnion',(a+b).elements()),('allIntersect',(a&b).elements()),('allExcept',(a-b).elements()),('setUnion',sa|sb),('setIntersect',sa&sb),('setExcept',sa-sb)]:
  assert sorted(v,key=lambda x:(x is None,x or 0))==z[k]
  total+=len(z[k])
 assert {x['value']:(x['m'],x['n']) for x in z['counts']}=={v:(a[v],b[v]) for v in sa|sb}
print('PASS 184 exact independent Counter/set inputs six operations,',total,'output rows incl NULL duplicates and maximum bounds')
