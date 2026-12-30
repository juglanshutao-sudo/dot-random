import random,json,subprocess,itertools
r=random.Random(177);Q=[list(a) for n in [1,2,4,8] for a in itertools.product([0,1],repeat=n)]
Q += [[r.randint(-1000000,1000000) for j in range(2**r.randint(0,6))] for i in range(200)]
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(Q).encode()))
for a,z in zip(Q,R):
 assert sorted(a)==z['output'];n=len(a);expected_stages=(n.bit_length()-1)*n.bit_length()//2
 assert len(z['stages'])==expected_stages and z['count']==n//2*expected_stages
 prev=a
 for st in z['stages']:
  endpoints=[];out=prev[:]
  for pair in st['pairs']:
   i,j=pair['i'],pair['j'];asc=pair['asc'];endpoints += [i,j]
   s=sorted([prev[i],prev[j]],reverse=not asc)
   assert pair['swap']==(s!=[prev[i],prev[j]])
   out[i],out[j]=s
  assert sorted(endpoints)==list(range(n)) and out==st['after'];prev=out
print('PASS',len(Q),'independent sorted oracle incl 0/1 principle small networks, complete disjoint compare stages and operation counts')
