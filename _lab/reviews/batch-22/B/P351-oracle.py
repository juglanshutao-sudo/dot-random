from itertools import product
from collections import Counter
import random,json,subprocess
r=random.Random(91);Q=[list(a) for n in range(8) for a in product([-1,0,1],repeat=n)]+[[r.randint(-999999,1000000) for j in range(r.randrange(1,2001))] for i in range(40)]
Q += [[1000000]*1001+[-1000000]*999,[-1000000]*1000+[1000000]*1000]
for start in range(0,len(Q),100):
 q=Q[start:start+100]
 out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(q).encode()))
 for a,z in zip(q,out):
  majority=next((k for k,v in Counter(a).items() if 2*v>len(a)),None)
  assert z['majority']==majority and z['frequency']==a.count(z['candidate'])
  stack=[]
  for t,v in zip(z['trace'],a):
   if stack and stack[-1]!=v:stack.pop()
   else:stack.append(v)
   assert t['balance']==len(stack)
   if stack:assert t['candidate']==stack[-1]
print('PASS',len(Q),'independent Counter majority and cancellation stack paths incl 2000-element extreme counts')
