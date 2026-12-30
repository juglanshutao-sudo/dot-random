import random,json,subprocess,itertools
rng=random.Random(98)
cases=[[],[[1,1]],[[1,1]]*48,[[i,0]for i in range(47,-1,-1)]]
for i in range(160):
 cases.append([[rng.randrange(-5,6),rng.randrange(-3,4)]for j in range(rng.randrange(1,49))])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(a=>M.sort(a.map(([a,b],id)=>({a,b,id}))))))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for seq,r in zip(cases,o):
 key=lambda x:(x['a'],x['b'])
 data=[dict(a=a,b=b,id=i)for i,(a,b)in enumerate(seq)]
 expected=sorted(data,key=key);num=sum(tuple(a)>tuple(b)for a,b in itertools.combinations(seq,2))
 assert r['sorted']==expected and r['inversions']==num
 a=data.copy();total=0
 for f in r['trace']:
  st,mid,end=f['start'],f['mid'],f['end'];L,R=a[st:mid],a[mid:end]
  assert f['left']==L and f['right']==R
  adds=sum(key(l)>key(q)for l in L for q in R);total+=adds
  out=sorted(L+R,key=key);a[st:end]=out
  assert f['added']==adds and f['total']==total and f['out']==out and f['state']==a
 assert a==expected and total==num
print(len(cases),'independent stable Python timsort and brute inversion totals / per-merge cross counts, all trace states')
