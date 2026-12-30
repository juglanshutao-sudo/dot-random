import random,json,subprocess
r=random.Random(185);Q=[['a','a'*500],['a'*100,'a'*500],['⟂','⟂a⟂'],['猫😀','猫😀猫😀'],['a','']]
for i in range(200):Q.append([''.join(r.choice('abc⟂🙂猫') for j in range(r.randrange(1,101))),''.join(r.choice('abc⟂🙂猫') for j in range(r.randrange(501)))])
O=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(...x))))"],input=json.dumps(Q).encode()))
total=0
for (p,t),z in zip(Q,O):
 a=list(p)+[None]+list(t);ref=[0]
 for i in range(1,len(a)):
  k=0
  while i+k<len(a) and a[k]==a[i+k]:k+=1
  ref.append(k)
 assert [v['z'] for v in z['rows']]==ref
 assert z['matches']==[i for i in range(len(t)-len(p)+1) if t.startswith(p,i)]
 total+=len(a)
print('PASS 205 naive exact Z arrays and Unicode substring positions,',total,'tokens, max100/500, sentinel literal distinct')
