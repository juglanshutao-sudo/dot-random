"""Independent exhaustive stable assignments and proposer optimal ranks for n<=6."""
import json,subprocess,itertools,random
rng=random.Random(63);cases=[]
for n in range(2,7):
 for q in range(14):cases.append(([rng.sample(range(n),n)for i in range(n)],[rng.sample(range(n),n)for i in range(n)]))
for n in [7,12]:
 for q in range(12):cases.append(([rng.sample(range(n),n)for i in range(n)],[rng.sample(range(n),n)for i in range(n)]))
r=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(([L,R])=>['L','R'].map(s=>M.solve(L,R,s)))))"],input=json.dumps(cases).encode()))
count=0
for (L,R),(left,right) in zip(cases,r):
 n=len(L);lrank=[[x.index(j)for j in range(n)]for x in L];rrank=[[x.index(i)for i in range(n)]for x in R]
 def rank(p):
  inv=[p.index(j)for j in range(n)];return [lrank[i][p[i]] for i in range(n)],[rrank[j][inv[j]]for j in range(n)]
 def stable(p):
  inv=[p.index(j)for j in range(n)];return not any(lrank[i][j]<lrank[i][p[i]] and rrank[j][i]<rrank[j][inv[j]] for i in range(n)for j in range(n))
 for x in [left,right]:
  p=x['pairs'];assert sorted(p)==list(range(n));assert stable(p);assert not x['blocking'];assert len(x['steps'])<=n*n;lr,rr=rank(p);assert [v+1 for v in lr]==x['leftRanks'] and [v+1 for v in rr]==x['rightRanks']
 if n<=6:
  valid=[p for p in itertools.permutations(range(n))if stable(p)];assert valid;count+=len(valid)
  leftRank,_=rank(left['pairs']);_,rightRank=rank(right['pairs']);ranks=[rank(p)for p in valid]
  assert leftRank==[min(x[0][i]for x in ranks)for i in range(n)];assert rightRank==[min(x[1][j]for x in ranks)for j in range(n)]
print('Independent exhaustive stable matching: 70 small cases n2–6,',count,'stable assignments total, both proposer optimality; 24 n7/12 cases no blocking, proposal bounds and ranks; all pass')
