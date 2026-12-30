import random,json,subprocess
rng=random.Random(13);cases=[]
for i in range(100):
 n=rng.randrange(1,65);v=[rng.randrange(-1000,1001)for _ in range(n)];ops=[]
 for j in range(100):
  ty=rng.choice(['add','prefix','range']);a=rng.randrange(1,n+1);b=rng.randrange(a,n+1)
  ops.append([ty,a,rng.randrange(-1000,1001)]if ty=='add'else [ty,rng.randrange(n+1)]if ty=='prefix'else [ty,a,b])
 cases.append([v,ops])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([v,ops])=>{let f=new M.Fenwick(v);return ops.map(([op,...a])=>({r:f[op](...a),v:f.values.slice(),b:f.bit.slice()}))})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (v,ops),res in zip(cases,o):
 n=len(v)
 # Determine bit node coverage using largest power of two dividing index, not lowbit bit-trick.
 def span(i):
  x=1
  while i%(2*x)==0:x*=2
  return i-x+1,i
 def query(i):
  rem=set(range(1,i+1));path=[]
  while rem:
   end=max(rem);l,r=span(end);group=set(range(l,r+1));assert group<=rem
   rem-=group;path.append(end)
  return path
 for (op,*a),z in zip(ops,res):
  if op=='add':
   i,d=a;v[i-1]+=d;expected=[j for j in range(1,n+1)if span(j)[0]<=i<=span(j)[1]]
  elif op=='prefix':
   i=a[0];expected=dict(sum=sum(v[:i]),path=query(i))
  else:
   l,r=a;expected=dict(sum=sum(v[l-1:r]),plus=query(r),minus=query(l-1))
  bits=[0]+[sum(v[span(j)[0]-1:j])for j in range(1,n+1)]
  assert z==dict(r=expected,v=v,b=bits)
print(len(cases),'random Fenwick arrays; 10000 operations exact naive sum/covered ranges, update and query path partition, bit values')
