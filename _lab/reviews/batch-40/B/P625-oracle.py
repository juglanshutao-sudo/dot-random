import json,subprocess,random,decimal,math
from decimal import Decimal as D
decimal.getcontext().prec=65
def ref(pe,n):
 p=D(str(pe));h=p/n
 if p==0:return [ [i/n for i in range(n+1)] for _ in range(3)]
 def seq(q):
  return [float((q**(n-i)-q**n)/(1-q**n)) if i<n else 1. for i in range(n+1)]
 return seq((1-h/2)/(1+h/2)),seq(1/(1+h)),[float(((p*i/n).exp()-1)/(p.exp()-1)) for i in range(n+1)]
def check(r):
 pe,n=r['Pe'],r['N'];c,u,e=ref(pe,n)
 for k,arr in [('ce',c),('up',u),('ex',e)]:
  assert max(abs(x-y)for x,y in zip(r[k],arr))<2e-10,(pe,n,k)
 for k,v in [('C',c),('U',u)]:
  assert abs(r['err'+k]-max(abs(x-y)for x,y in zip(v,e)))<2e-10
  assert r['non'+k]==any(v[i]<v[i-1]-1e-10 for i in range(1,n+1))
  assert max(abs(x-y) for x,y in zip(r['bounds'+k],[min(v),max(v)]))<2e-10
if __name__=='__main__':
 archive=json.load(open('evidence/experiment.json'));assert len(archive)==30
 for r in archive:check(r)
 rng=random.Random(625);cases=[[n*2,n]for n in [8,16,32]]+[[1e-9,256],[99.999,8],[0,256]]+[[rng.uniform(0,100),rng.choice([8,16,32,64,128,256])]for _ in range(96)]
 js="const m=require('./model');let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(v=>m.calc(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for r in out:check(r)
 print('PASS 30 archived +',len(out),'fresh incl Pe_h=2 and near-zero; Decimal closed-form geometric recurrence, exact analytical, errors, bounds and monotonic flag')
