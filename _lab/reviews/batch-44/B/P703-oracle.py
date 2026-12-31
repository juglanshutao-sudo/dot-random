import json,random,subprocess
def ref(A,B):
 n,m=len(A),len(B);rows=[[0]*m for _ in A]
 for mask in range(1,1<<n):
  idx=[i for i in range(n)if(mask>>i)&1];v=[A[i]for i in idx]
  if any(x>=y for x,y in zip(v,v[1:])):continue
  j=-1
  for x in v[:-1]:
   try:j=B.index(x,j+1)
   except ValueError:j=m;break
  for q in range(j+1,m):
   if B[q]==v[-1]:
    for i in range(idx[-1],n):rows[i][q]=max(rows[i][q],len(v))
 dp=rows[-1]if rows else [0]*m;return rows,dp,max(dp,default=0)
def check(a,b,r):
 rows,dp,k=ref(a,b);assert r['rows']==rows and r['dp']==dp and r['length']==k,(a,b,r,rows)
 z=r['witness'];assert len(z)==k
 for x in z:assert a[x['i']]==b[x['j']]==x['v']
 assert all(all(x[key]<y[key]for key in ['i','j','v'])for x,y in zip(z,z[1:]))
if __name__=='__main__':
 rng=random.Random(703);cases=[[[],[]],[[1,1,1],[1,1]],[[3,4,9,1,10],[5,3,8,9,10,2,1]]]+[[[rng.randrange(-5,6)for i in range(rng.randrange(13))],[rng.randrange(-5,6)for i in range(rng.randrange(16))]]for _ in range(100)]
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (a,b),r in zip(cases,out):check(a,b,r)
 print('PASS 103 fresh subsequence cases independently enumerate increasing A subsets then exact B ending positions, all prefix rows and concrete witness')
