from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P534-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
b=[0]*25
for i in (0,7,11,16,18):b[i]=1
for i in (8,13,17,23,24):b[i]=2
b[12]=3
s=dict(b=b,turn=1,phase='soldier',win=0,why='')
expected=R.play(s,0,6)
assert expected and expected['win']==1 and expected['why']=='无法完成回合'
actual=candidate(p,'const M=require("./core");console.log(JSON.stringify(M.play('+json.dumps(s)+',0,6)))')
assert actual==expected
print('PASS synthetic non-start board: blue 0→6 forced maximum, orange blocked neutron, blue wins')
