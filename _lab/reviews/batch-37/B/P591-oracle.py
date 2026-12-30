import json,random,subprocess,statistics,math,itertools
rng=random.Random(994);cases=[]
for _ in range(200):
 a=sorted(rng.randrange(-10**9,10**9+1)for i in range(rng.randrange(101)));b=sorted(rng.randrange(-10,11)for i in range(rng.randrange(101)))
 if a or b:cases.append([a,b])
cases += [[[],[1]],[[1],[]],[[0]*100,[0]*100],[[-10**9],[10**9]],[[1,2,3,4],[10]],[[1],[2,3,4,5,6]]]
js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(c=>m.solve(...c))))"
rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),capture_output=True,text=True,check=True).stdout)
for (a,b),r in zip(cases,rs):
 s=sorted(a+b);v=statistics.median(s);assert r['value']==r['mergeValue']==v and r['merged']==s
 i,j=r['i'],r['j'];h=(len(s)+1)//2;assert 0<=i<=len(a) and 0<=j<=len(b) and i+j==h
 left=a[:i]+b[:j];right=a[i:]+b[j:];assert max(left)==r['L'] and (r['R']==min(right)if right else r['R'] is None)
 assert not right or max(left)<=min(right)
 assert r['trace'][-1]['action']=='有效'
 assert len(r['trace'])<=min(len(a),len(b)).bit_length()+1 and r['swap']==(len(a)>len(b))
print('PASS',len(cases),'fresh sorted arrays using independent full sort/median and final partition witness, shorter-array search bounds')
