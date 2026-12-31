from pathlib import Path
import sys,hashlib,json,subprocess,random
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
r=random.Random(355);cases=[]
for m,n in [(1,1),(1,20),(20,1),(20,20),(2,17),(17,2),(8,9)]:
 for i in range(25):
  X=sorted(r.randrange(-30,31) for _ in range(m));Y=sorted(r.randrange(-30,31) for _ in range(n));a=[[x+y for y in Y] for x in X]
  for t in [r.randrange(-80,81),r.choice(r.choice(a))]:cases.append((a,t))
cases += [([[1]*20 for _ in range(20)],x) for x in [0,1,2]]
js=r"""const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([a,t])=>{let q=0;let rows=a.map(r=>new Proxy(r,{get(x,k){if(typeof k==='string'&&/^\d+$/.test(k))q++;return Reflect.get(x,k)}}));let x=m.stairs(rows,t),a1=q;q=0;let y=m.rowBinary(rows,t),b=q;return [x,y,a1,b]})))"""
# Source uses two reads of visited value (comparison and trace); count via actual reads therefore /2
def check(a,t,x,y,c,d):
 m,n=len(a),len(a[0]);truth={(i,j) for i,row in enumerate(a) for j,v in enumerate(row) if v==t}
 for z,reads in [(x,c),(y,d)]:
  assert bool(z['found'])==bool(truth)
  if truth:assert tuple(z['found']) in truth
  assert reads==2*z['cmp']==2*len(z['trace'])
  for e in z['trace']:assert e['v']==a[e['r']][e['c']] and e['d']==(e['v']>t)-(e['v']<t)
 # Explicit path elimination independent of source state recursion
 R=set(range(m));C=set(range(n))
 for v in x['trace']:
  i,j=min(R),max(C);assert [i,j]==[v['r'],v['c']]
  if a[i][j]>t:C.remove(j)
  elif a[i][j]<t:R.remove(i)
  else:break
 assert x['cmp']<=m+n-1
 # maintain candidate column sets independently in every row
 pos=0
 for i,row in enumerate(a):
  C=list(range(n))
  while C:
   v=y['trace'][pos];pos+=1;j=C[(len(C)-1)//2];assert (i,j)==(v['r'],v['c'])
   if a[i][j]==t:break
   C=[k for k in C if (k<j if a[i][j]>t else k>j)]
  if C:break
 assert pos==y['cmp']
for i in range(0,len(cases),60):
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cases[i:i+60])]))
 for (a,t),(x,y,c,d) in zip(cases[i:i+60],out):check(a,t,x,y,c,d)
print(len(cases),'new monotone matrix/target fixtures with exhaustive scan, actual independent indexed reads, elimination traces')
# Reference workloads repeat matrices, so generate independently and pass via stdin one stratum at a time.
js2="""const m=require(process.argv[1]),fs=require('fs');const rows=JSON.parse(fs.readFileSync(0,'utf8'));console.log(JSON.stringify(rows.map(([a,ts])=>ts.map(t=>[m.stairs(a,t),m.rowBinary(a,t)].map(v=>[v.found,v.cmp])))))"""
def reconstruct(m,n,seed):
 a=[];t=seed
 for i in range(m):
  row=[]
  for j in range(n):
   t=(t*1664525+1013904223)&0xffffffff
   row.append(max(a[i-1][j] if i else 0,row[j-1] if j else 0)+(t>>8)%7)
  a.append(row)
 return a
for z in map(json.loads,(p/'evidence/experiment.log').read_text().splitlines()):
 m,n,mode=z['m'],z['n'],z['mode'];rows=[]
 for seed in range(1,31):
  k=(seed*2654435761)&0xffffffff;a=reconstruct(m,n,k);ts=[]
  def rng(q):
   global k
   k=(k*1664525+1013904223)&0xffffffff
   return (k>>8)%q
  for _ in range(20):ts.append(a[rng(m)][rng(n)] if mode=='hit' else rng(a[-1][-1]+3)-1 if mode=='uniform' else a[0][0]-1 if mode=='below' else a[-1][-1]+1)
  rows.append((a,ts))
 v=json.loads(subprocess.check_output(['node','-e',js2,str((p/'model.js').resolve())],input=json.dumps(rows).encode()))
 count=[0,0];wins=[0,0,0]
 for (a,ts),out in zip(rows,v):
  truth=set(sum(a,[]))
  for t,((x,c),(y,d)) in zip(ts,out):
   assert bool(x)==bool(y)==(t in truth);assert c<=m+n-1 and d<=m*(n.bit_length())
   if x:assert a[x[0]][x[1]]==t and a[y[0]][y[1]]==t
   count[0]+=c;count[1]+=d;wins[0 if c<d else 1 if c>d else 2]+=1
 assert count==z['comparisons'] and wins==z['fewerStairsBinaryTie']
print('12000 archived generated matrix queries across 20 strata: independently rebuilt matrices/targets and truth; totals/wins reproduced')
