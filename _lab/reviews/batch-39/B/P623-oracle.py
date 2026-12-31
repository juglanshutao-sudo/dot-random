import json,random,subprocess,collections,itertools
def check(a,r):
 seq=sorted(enumerate(a),key=lambda x:x[1]);expected=[{'id':i,'key':v}for i,v in seq]
 assert r['out']==r['insertion']==expected
 lo=min(a,default=0);hi=max(a,default=-1);f=collections.Counter(a);cnt=[f[i]for i in range(lo,hi+1)]
 assert [r['lo'],r['hi'],r['counts']]==[lo,hi,cnt]
 assert r['starts']==[sum(cnt[:i])for i in range(len(cnt))]
 slots={i:j for j,(i,v)in enumerate(seq)}
 assert r['steps']==[{'id':i,'key':v,'slot':slots[i]}for i,v in enumerate(a)]
 shifts=sum(a[i]>a[j]for i in range(len(a))for j in range(i+1,len(a)))
 assert r['shiftWrites']==shifts and r['comparisons']==shifts+sum(any(x<=v for x in a[:i])for i,v in enumerate(a)if i)
 assert r['writes']==r['countIncrements']==len(a) and r['prefixSlots']==len(cnt) and r['insertWrites']==max(0,len(a)-1)
if __name__=='__main__':
 rng=random.Random(799);cases=[list(a)for n in range(7)for a in itertools.product([-1,0,1],repeat=n)]+[[rng.randrange(-50,51)for _ in range(rng.randrange(81))]for _ in range(65)]+[[5]*80,list(range(-40,40)),list(range(39,-41,-1))]
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(m.solve)))"
 r=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for a,z in zip(cases,r):check(a,z)
 print('PASS',len(cases),'fresh arrays independent stable key/id sort, bucket prefix and inversion-derived insertion counters')
