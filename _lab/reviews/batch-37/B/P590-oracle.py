import json,random,subprocess
def direct(n,k):
 a=list(range(1,n+1));pos=0;out=[]
 while a:
  size=len(a);i=(pos+k-1)%size;v=a.pop(i);out.append((size,i+1,v));pos=i
 return out
if __name__=='__main__':
 rng=random.Random(657);cases=[(n,str(k))for n in range(1,31)for k in [1,2,3,5,7,11,10**29+7]]
 cases += [(rng.randint(1,150),str(rng.randint(1,10**30-1)))for _ in range(50)]
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(([n,k])=>m.solve(n,BigInt(k)))))"
 rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),capture_output=True,text=True,check=True).stdout);cnt=0
 for (n,k),r in zip(cases,rs):
  z=direct(n,int(k));assert r['order']==[x[2]for x in z]
  assert [(s['size'],s['rank'],s['item'])for s in r['steps']]==z
  for s in r['steps']:
   assert 1<=s['probes']<=n.bit_length()
   i=s['item'];writes=0
   while i<=n:writes+=1;i+=i&-i
   assert writes==s['writes']
  cnt+=len(z)
 print('PASS',len(cases),'fresh Josephus cases,',cnt,'eliminations direct list index/rank, Fenwick update count and probe bound')
