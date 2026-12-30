import random,json,subprocess
r=random.Random(74);Q=[['',['','a']],['a'*1000,['a'*1000,'a'*999+'b']],['猫😀猫',['猫猫','😀']]] 
for i in range(140):
 s=''.join(r.choice('a猫🙂é\u0301') for j in range(r.randrange(100)));patterns=['']
 for j in range(24):
  if j%2 and s:
   a=r.randrange(len(s));b=r.randrange(a,len(s)+1);patterns.append(s[a:b])
  else:patterns.append(''.join(r.choice('a猫🙂é\u0301') for k in range(r.randrange(9))))
 Q.append([s,patterns])
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([s,q])=>{let a=M.build(s);return [a.count,a.nodes.length,q.map(x=>M.query(a,x).found)]})))"],input=json.dumps(Q).encode()))
for (s,qs),(cnt,n,found) in zip(Q,out):
 expected=len({s[i:j] for i in range(len(s)) for j in range(i+1,len(s)+1)})
 assert cnt==expected and 1<=n<=max(2*len(s),1) and found==[q in s for q in qs]
print('PASS 143 independent brute substring sets and',sum(len(x[1]) for x in Q),'membership queries; Unicode and max1000')
