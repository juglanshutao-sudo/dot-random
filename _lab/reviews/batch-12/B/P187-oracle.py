import random,json,subprocess,decimal
from decimal import Decimal as D
rng=random.Random(52);cases=[]
for i in range(240):
 s=[rng.randrange(256)for _ in range(3)]+[rng.choice([0,1,rng.randrange(1001)/1000])]
 b=[rng.randrange(256)for _ in range(3)]+[rng.choice([0,1,rng.randrange(1001)/1000])]
 cases.append([s,b])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(x=>M.over(...x))))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
err=0
for (s,b),r in zip(cases,o):
 S=list(map(lambda x:D(str(x)),s));B=list(map(lambda x:D(str(x)),b))
 # Independent weighted premultiplied source + background contributions, uncovered fraction.
 ws=S[3];wb=(1-ws)*B[3];a=ws+wb
 out=[(S[i]*ws+B[i]*wb)/a for i in range(3)]+[a]if a else [D(0)]*4
 d=max(abs(v-float(w))for v,w in zip(r,out));err=max(err,d);assert d<1e-11
print(len(cases),'independent Decimal compositing source/opaque/transparent cases; max discrepancy',err)
