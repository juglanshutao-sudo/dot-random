import json,subprocess,random
from collections import Counter
from reference import poly_ref
def norm(a):
 c=Counter()
 for i,v in a:c[i]+=int(v)
 return [(i,c[i])for i in sorted(c)if c[i]]
def ref(a,b):
 A=norm(a);B=norm(b);la=A[-1][0]+1 if A else 0;lb=B[-1][0]+1 if B else 0;z=poly_ref(A,B);d=dict(z)
 return dict(sparse=[[i,str(v)]for i,v in z],dense=[str(d.get(i,0))for i in range(la+lb-1 if la and lb else 0)],sparseOps=len(A)*len(B),denseOps=la*lb,la=la,lb=lb)
if __name__=='__main__':
 rng=random.Random(639);cases=[]
 for _ in range(86):
  cases.append([[[rng.randrange(257),str(rng.randrange(-10**29,10**29))]for _ in range(rng.randrange(41))]for _ in range(2)])
 cases += [[[[256,'9'*30]],[[256,'9'*30]]],[[[1,'1'],[1,'-1']],[[4,'3']]],[[[0,'1'],[1,'1']],[[0,'1'],[1,'-1']]]]
 js="const M=require('./model');const f=a=>M.parse(a.map(([i,v])=>i+' '+v).join('\\n'));console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([a,b])=>{let r=M.solve(f(a),f(b));return {...r,sparse:[...r.sparse]}}),(k,v)=>typeof v==='bigint'?String(v):v))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (a,b),r in zip(cases,out):assert ref(a,b)==r
 print('PASS 89 fresh exact sparse products Python arbitrary integers normalized duplicate/cancel, dense slots, coefficients and operation counts')
