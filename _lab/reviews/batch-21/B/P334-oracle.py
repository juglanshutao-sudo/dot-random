import random,json,subprocess
rng=random.Random(77);S=['','😊','a'*100,'abc'*66]+[''.join(rng.choice('aZ🤖猫é\u0301') for _ in range(rng.randrange(100))) for i in range(250)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(s=>M.solve(s))))"],input=json.dumps(S).encode()))
for s,o in zip(S,out):
 odd=[0]*len(s);even=odd.copy();best=(0,0)
 for i in range(len(s)):
  for j in range(i+1,len(s)+1):
   p=s[i:j]
   if p!=p[::-1]:continue
   n=j-i
   if n%2:odd[i+n//2]=max(odd[i+n//2],(n+1)//2)
   else:even[i+n//2]=max(even[i+n//2],n//2)
   best=max(best,(n,-i))
 for k in ['naive','manacher']:
  x=o[k];assert x['odd']==odd and x['even']==even and x['best']==dict(start=-best[1],length=best[0])
print('PASS',len(S),'independent exhaustive palindrome substring enumerations: Unicode / empty / repeats/earliest tie, both radius arrays')
