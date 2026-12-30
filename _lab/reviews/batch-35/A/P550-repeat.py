from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P550-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
b=[0]*25;b[0]=1;b[24]=2;s=dict(b=b,turn=1,forced=-1,win=0,reason='',seen={''.join(map(str,b))+'1':1})
cycle=[[0,1],[24,23],[1,0],[23,24]]*2
states=[]
for i,j in cycle:
 s=R.play(s,i,j);assert s;states.append(s)
assert states[-1]['win']==3 and states[-1]['reason']=='三次重复局面'
s0=dict(b=b,turn=1,forced=-1,win=0,reason='',seen={''.join(map(str,b))+'1':1})
got=candidate(p,'const M=require("./core");let s='+json.dumps(s0)+';console.log(JSON.stringify('+json.dumps(cycle)+'.map(([i,j])=>s=M.play(s,i,j))))')
assert got==states
print('PASS synthetic sparse 2-piece legal-cycle state: after two 4-turn cycles, third repetition draw')
