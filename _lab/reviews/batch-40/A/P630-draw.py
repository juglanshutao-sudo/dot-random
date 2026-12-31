from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P630-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();b=[0]*36;b[0]=1;b[35]=2
s={**R.start(),'b':b,'seen':{''.join(map(str,b))+'1':1}}
cycle=[[0,1],[35,34],[1,0],[34,35]]*2;t=s;states=[]
for i,j in cycle:t=R.play(t,i,j);assert t;states.append(t)
assert t['win']==3 and '三次' in t['why']
got=candidate(p,'const M=require("./core");let s='+json.dumps(s)+';console.log(JSON.stringify('+json.dumps(cycle)+'.map(([i,j])=>s=M.play(s,i,j))))');assert got==states
s={**s,'quiet':59};t=R.play(s,0,1);assert t['win']==3 and t['why']=='60步无捕，按余子数'
assert candidate(p,'const M=require("./core");console.log(JSON.stringify(M.play('+json.dumps(s)+',0,1)))')==t
print('PASS synthetic sparse board third repetition & 59→60 equal-piece adjudication')
