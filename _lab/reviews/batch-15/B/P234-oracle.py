import json,random,subprocess
rng=random.Random(234); cases=[]
for _ in range(220):
 L=rng.randrange(20,601);n=rng.randrange(1,9);p=[rng.randrange(0,20) for _ in range(n)];offset=rng.randrange(-1000,1001)
 cases.append([L,p,offset])
cases += [[20,[0],0],[20,[0,0],100],[100,[0,7],-9],[100,[7,0],9],[600,[],0]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([l,p,o])=>M.solve(l,p.length?p.join(','):'none',o))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (L,p,offset),r in zip(cases,out):
 pp=p*2 if len(p)%2 else p;period=sum(pp)
 assert r['pattern']==pp and r['period']==period
 pattern=[int(i%2==0) for i,k in enumerate(pp) for j in range(k)]
 expect=[pattern[(i+offset)%period] if period else 1 for i in range(L)]
 actual=[sum(a<=i and i+1<=b for a,b in r['intervals']) for i in range(L)]
 assert actual==expect and sum(expect)==r['painted']
 assert r['phase']==offset%period if period else r['phase']==0
print('PASS 225 dash sequences independent integer segment occupancy, odd repeat/neg offset/zero cases')
