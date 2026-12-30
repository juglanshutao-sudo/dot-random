import math,itertools,random,json,subprocess
def brute(a):
 best=(0,None,None,0)
 for i in range(len(a)):
  h=float('inf')
  for j in range(i,len(a)):
   h=min(h,a[j]);area=h*(j-i+1)
   if area>best[0]:best=(area,i,j,h)
 return dict(zip(['area','l','r','h'],best))
if __name__=='__main__':
 rng=random.Random(889);cases=[list(a)for n in range(8)for a in itertools.product(range(3),repeat=n)]
 cases += [[rng.randrange(0,1000001)for _ in range(rng.randrange(81))]for _ in range(70)]
 cases += [[0]*80,[1000000]*80,list(range(80)),list(range(80,0,-1)),[3,3,0,3,3]]
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(m.solve)))"
 rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for a,r in zip(cases,rs):
  assert r['best']==brute(a),(a,r['best'],brute(a))
  for z in r['events']:
   h=z['h'];l,i=z['l'],z['i'];assert z['stack']==sorted(set(z['stack']))
   if z['action']=='出栈':
    assert 0<=l<i<=len(a) and min(a[l:i])==h and z['area']==h*(i-l) and (i==len(a)or a[i]<h)
   else:assert a[i]==h and z['area'] is None
 print('PASS',len(cases),'fresh histograms via all intervals including deterministic tie; all event witness areas and increasing stack heights')
