import random,json,subprocess,math
rng=random.Random(494);cs=[]
for i in range(150):
 n=rng.randint(1,24);f=[rng.randint(1,n)for j in range(n)];start=rng.randint(1,n);k=rng.choice([0,1,rng.randint(1,500),rng.randrange(10**59,10**60)])
 cs.append([f,start,str(k)])
cs += [[[1],1,'9'*60],[[i+1 for i in range(1,24)]+[24],1,'9'*60],[[i+1 for i in range(1,24)]+[1],12,'9'*60],[[2,1,4,3],3,'0']]
bad=[[[1],1,'-1'],[[2],1,'0'],[[1],2,'3'],[[1],1,'1'+'0'*60], [[],1,'0']]
code="""const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(([f,s,k])=>{try{return m.solve(f,s,BigInt(k))}catch(e){return {error:e.message}}}),(k,v)=>typeof v==='bigint'?v.toString():v))"""
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs+bad).encode()))
def orbit(f,u):
 seen={};route=[]
 while u not in seen:
  seen[u]=len(route);route.append(u);u=f[u-1]
 return route,seen[u]
def step(f,u,k):
 a,t=orbit(f,u);i=k if k<len(a)else t+(k-t)%(len(a)-t);return a[i]
for (f,start,K),r in zip(cs,out):
 k=int(K);a,t=orbit(f,start);period=len(a)-t
 idx=k if k<len(a)else t+(k-t)%period
 assert r['route']==a and r['tail']==t and r['period']==period and r['idx']==idx and r['node']==a[idx]
 assert len(r['levels'])==max(1,k.bit_length())
 for i,L in enumerate(r['levels']):assert L==[step(f,u,1<<i)for u in range(1,len(f)+1)]
 node=start;bits=[i for i in range(k.bit_length())if (k>>i)&1];assert len(bits)==len(r['jumps'])
 for i,j in zip(bits,r['jumps']):
  nxt=step(f,node,1<<i);assert [j['bit'],int(j['distance']),j['from'],j['to']]==[i,1<<i,node,nxt];node=nxt
 assert node==r['node']
 if k<=500:
  v=start
  for i in range(k):v=f[v-1]
  assert v==r['node']
for r in out[len(cs):]:assert 'error' in r,r
print('PASS',len(cs),'independent cycle/tail decomposition for every vertex and power-of-two jump, exact 60-digit k-th successor and set-bit traces, direct bounded iteration, 5 invalid cases')
