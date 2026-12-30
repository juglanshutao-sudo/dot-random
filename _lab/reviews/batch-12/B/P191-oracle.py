import random,json,subprocess
rng=random.Random(49);cases=[[[0],0],[[1,2,3,0],0],[[1,2,3,3],0]]
for i in range(220):
 n=rng.randrange(1,65);cases.append([[rng.randrange(n)for _ in range(n)],rng.randrange(n)])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(x=>M.solve(...x))))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (f,s),r in zip(cases,o):
 path=[];seen={};i=s
 while i not in seen:seen[i]=len(path);path.append(i);i=f[i]
 mu=seen[i];lam=len(path)-mu;entry=i
 def at(n):return path[n]if n<len(path)else path[mu+(n-mu)%lam]
 meeting=next(k for k in range(1,3*len(path)+2)if at(k)==at(2*k))
 trace=[dict(phase='start',tortoise=s,hare=s)]+[dict(phase='meet',tortoise=at(k),hare=at(2*k),round=k)for k in range(1,meeting+1)]
 trace.append(dict(phase='reset',tortoise=s,hare=at(2*meeting),mu=0))
 trace.extend(dict(phase='entry',tortoise=at(k),hare=at(2*meeting+k),mu=k)for k in range(1,mu+1))
 trace.extend(dict(phase='length',tortoise=entry,hare=at(mu+k),lambda_=k)for k in range(1,lam+1))
 for t in trace:
  if 'lambda_'in t:t['lambda']=t.pop('lambda_')
 assert r=={'mu':mu,'lambda':lam,'entry':entry,'calls':3*meeting+2*mu+lam,'trace':trace}
print(len(cases),'functional graphs independent visited position cycle oracle, all Floyd phase traces and exact successor reads')
