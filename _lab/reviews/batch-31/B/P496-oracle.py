import json,subprocess,random,math,functools
rng=random.Random(496)
# Independent generating function coefficients, accumulated by multiplying
# each geometric series 1/(1-x^m), snapshot after each allowed part.
N=500;dp=[[1]+[0]*N]
for m in range(1,N+1):
 prev=dp[-1];cur=prev[:]
 for i in range(m,N+1):cur[i]+=cur[i-m]
 dp.append(cur)
def count(s,m):return dp[min(m,s)][s]
# Independent Euler pentagonal recurrence for unrestricted totals.
Euler=[1]
for n in range(1,N+1):
 z=0;k=1
 while k*(3*k-1)//2<=n:
  g1=k*(3*k-1)//2;g2=k*(3*k+1)//2;sign=1 if k%2 else -1
  z+=sign*Euler[n-g1]
  if g2<=n:z+=sign*Euler[n-g2]
  k+=1
 Euler.append(z)
assert all(count(n,n)==Euler[n]for n in range(N+1))
def enum(n,m):
 if n==0:yield [];return
 for k in range(1,min(n,m)+1):
  for tail in enum(n-k,k):yield [k]+tail
groups=[];expect=[]
for n in list(range(17))+[20,30,50,100,250,500]:
 total=Euler[n]
 ranks=list(range(1,total+1))if n<=16 else sorted(set([1,total,(total+1)//2]+[rng.randint(1,total)for i in range(12)]))
 groups.append([n,list(map(str,ranks))]);expect.append(ranks)
code="""const m=require('./model.js');let cs=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(cs.map(([n,rs])=>{let t=m.prepare(n);return {total:t.total,rows:rs.map(q=>{let u=m.unrank(t,BigInt(q));return {u,r:m.rank(t,u.parts)}})}}),(k,v)=>typeof v==='bigint'?v.toString():v))"""
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(groups).encode()))
rows=0
for (n,_),rr,z in zip(groups,expect,out):
 assert int(z['total'])==Euler[n]
 universe=list(enum(n,n))if n<=20 else None
 if universe is not None:assert len(universe)==Euler[n] and universe==sorted(universe)
 for rank,a in zip(rr,z['rows']):
  u,r=a['u'],a['r'];parts=u['parts'];assert sum(parts)==n and parts==sorted(parts,reverse=True) and all(x>0 for x in parts)
  assert int(u['rank'])==int(r['rank'])==rank and r['parts']==parts
  if universe is not None:assert parts==universe[rank-1]
  s=n;m=n;q=rank;cum=1
  for part,us,rs in zip(parts,u['steps'],r['steps']):
   skip=sum(count(s-j,j)for j in range(1,part));block=count(s-part,part)
   q-=skip;cum+=skip;assert 1<=q<=block
   assert [us['left'],us['max'],us['part'],int(us['skip']),int(us['block']),int(us['rank'])]==[s,m,part,skip,block,q]
   assert [rs['left'],rs['max'],rs['part'],int(rs['skip']),int(rs['block']),int(rs['rank'])]==[s,m,part,skip,block,cum]
   s-=part;m=part
  assert s==0 and q==1 and cum==rank and len(u['steps'])==len(r['steps'])==len(parts)
  rows+=1
print('PASS',rows,'full small-order/unrank/rank and large n sampled rank traces; independent partition generating function restricted counts, full Euler totals to n500, p(500)=',Euler[500])
