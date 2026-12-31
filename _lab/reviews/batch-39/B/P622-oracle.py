import random,json,subprocess,itertools
from reference import spanning
def ref(n,a,chosen=None):
 trees=list(spanning(n,[(e['u'],e['v'],e['w'])for e in a]))
 w=min(v for v,_ in trees);strict=min((v for v,_ in trees if v>w),default=None)
 different=min((v for v,q in trees if set(q)!=set(chosen)),default=None)if chosen is not None else None
 return w,different,strict,trees
def check(n,a,z):
 mst=z['min'];w,alt,strict,trees=ref(n,a,mst['ids'])
 assert [mst['cost'],z['alt']['cost']if z['alt']else None,z['strict']['cost']if z['strict']else None]==[w,alt,strict]
 D={tuple(q):v for v,q in trees}
 for k in ['min','alt','strict']:
  r=z[k]
  if r:
   assert D[tuple(sorted(r['ids']))]==r['cost']
   if k!='min':assert set(r['ids'])==(set(mst['ids'])-{r['drop']})|{r['add']}
 for r in z['swaps']:assert D[tuple(sorted(r['ids']))]==r['cost']
if __name__=='__main__':
 rng=random.Random(619);cases=[]
 for _ in range(104):
  n=rng.randint(2,8);a=[{'u':rng.randrange(v),'v':v,'w':rng.randrange(-4,5)}for v in range(1,n)]
  free=[(u,v)for u,v in itertools.combinations(range(n),2)if not any(x['u']==u and x['v']==v for x in a)];rng.shuffle(free)
  a.extend({'u':u,'v':v,'w':rng.randrange(-4,5)}for u,v in free[:rng.randint(0,min(len(free),14-len(a)))])
  rng.shuffle(a);cases.append([n,a])
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(c=>m.solve(...c))))"
 r=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (n,a),z in zip(cases,r):check(n,a,z)
 print('PASS',len(cases),'fresh graphs, independent spanning edge-subset enumeration with set-component unions; min/alt/strict and all exchange witnesses')
