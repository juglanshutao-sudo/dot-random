from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P614-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();b=[0]*49;b[1]=1;b[47]=3
s={**R.start(),'b':b,'seen':{''.join(map(str,b))+'1':1}}
cycle=[[1,2],[47,46],[2,1],[46,47]]*2
t=s;states=[]
for i,j in cycle:t=R.play(t,i,j);assert t;states.append(t)
assert t['win']==3 and '三次' in t['why']
got=candidate(p,'const M=require("./core");let s='+json.dumps(s)+';console.log(JSON.stringify('+json.dumps(cycle)+'.map(([i,j])=>s=M.play(s,i,j))))');assert got==states
s={**s,'quiet':79};t=R.play(s,1,2);assert t['win']==3 and t['why']=='80步无吃子'
assert candidate(p,'const M=require("./core");console.log(JSON.stringify(M.play('+json.dumps(s)+',1,2)))')==t
print('PASS synthetic legal sparse board, two cycles third repetition and 79→80 quiet draw')
