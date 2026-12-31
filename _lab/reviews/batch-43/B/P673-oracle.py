import numpy as np,math,json,subprocess,random
from reference import wave
def ref(x):
 w,cp,cg=wave(x,1,1);sh=1;deep=x**-.5
 return dict(x=x,w=w,cp=cp,cg=cg,sh=sh,deep=deep,shP=abs(sh-cp)/cp,shG=abs(sh-cg)/cg,dpP=abs(deep-cp)/cp,dpG=abs(deep/2-cg)/cg)
def check(r):
 ex=ref(r['x']);assert all(abs(r[k]-v)<=max(1e-14,abs(v)*1e-11)for k,v in ex.items()),(r,ex)
if __name__=='__main__':
 rows=json.load(open('evidence/experiment.json'));assert len(rows)==81
 for r in rows:check(r)
 rng=random.Random(673);cases=[.01,20,.1,1,10]+[.01*2000**rng.random()for _ in range(100)]
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.calc(v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for r in out:check(r)
 print('PASS 81 archived +105 fresh gravity-wave dispersion, independent complex-step derivative group speed and exact depth-limit relative errors')
