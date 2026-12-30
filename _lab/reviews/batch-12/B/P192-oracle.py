import random,json,subprocess,itertools,functools
rng=random.Random(26);cases=[['0']*16,['1']*16,['x']*16,['1']+['x']*15,['1','0']*8,['1','x','0','0']*4]
for i in range(160):cases.append(rng.choices(['0','1','x'],weights=[5,5,2],k=16))
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(M.solve)))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for t,r in zip(cases,o):
 on=sum(1<<i for i,v in enumerate(t)if v=='1');off=sum(1<<i for i,v in enumerate(t)if v=='0')
 cubes=[]
 # Enumerate all ternary variable assignments independently, including nonprime cubes.
 for q in itertools.product([-1,0,1],repeat=4):
  cells=sum(1<<i for i in range(16)if all(x==-1 or x==((i>>(3-j))&1)for j,x in enumerate(q)))
  if cells&off==0 and cells&on:
   literal=sum(v>=0 for v in q);cubes.append((cells,cells&on,literal))
 # Independent shortest cover state DP advancing union mask; dominates by lexicographic cost.
 dp={0:(0,0)}
 for i in range(16):
  if on in dp:break
  nd=dp.copy()
  for cover,cost in dp.items():
   for cells,covered,lit in cubes:
    new=cover|covered;v=(cost[0]+1,cost[1]+lit)
    if new not in nd or v<nd[new]:nd[new]=v
  if nd==dp:break
  dp=nd
 assert (len(r['terms']),r['literals'])==dp[on]
 cover=0
 for x in r['terms']:
  mask,bits=x['mask'],x['bits'];cells=sum(1<<i for i in range(16)if (i&mask)==bits);assert cells==x['cells'] and not cells&off;cover|=cells
 assert cover&on==on
 primes=[c for c in cubes if not any(c[0]!=b[0]and c[0]&b[0]==c[0]for b in cubes)]
 assert r['primes']==len(primes)
print(len(cases),'truth tables independent ternary cube enumeration + iterative cover-state exact lexicographic minimization, on/off and prime count')
