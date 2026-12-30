from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P598-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();b=[0]*25;b[0]=1;b[24]=2
s={**R.start(),'b':b,'seen':{''.join(map(str,b))+'1':1}}
cycle=[[0,1,'P'],[24,23,'P'],[1,0,'P'],[23,24,'P']]*2
states=[];t=s
for i,j,k in cycle:t=R.play(t,i,j,k);states.append(t)
assert states[-1]['win']==3 and '三次' in states[-1]['why']
got=candidate(p,'const M=require("./core");let s='+json.dumps(s)+';console.log(JSON.stringify('+json.dumps(cycle)+'.map(([i,j,k])=>s=M.play(s,i,j,k))))');assert got==states
s={**s,'quiet':59};t=R.play(s,0,1,'P');assert t['win']==3 and t['why']=='60步未吃'
assert candidate(p,'const M=require("./core");console.log(JSON.stringify(M.play('+json.dumps(s)+',0,1,"P")))')==t
print('PASS synthetic legal sparse board: 2 cycles third repetition, 59→60 quiet draw')
