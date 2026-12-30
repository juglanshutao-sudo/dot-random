from common import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P566-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();samples,_,_,_,_=R.scenarios()
# Find actual final placement without immediate mill and follow a legal ordinary move.
case=next((s,i,j) for s,i,j in samples if i==-1 and sum(s['reserve'])==1 and not R.play(s,i,j)['capture'] and not R.play(s,i,j)['win'])
s,i,j=case;n=R.play(s,i,j);assert n['quiet']==0 and sum(n['reserve'])==0
step=next((u,v) for u,v in R.moves(n) if not R.play(n,u,v)['capture'] and not R.play(n,u,v)['win'])
states=[[s,i,j],[n,*step],[{**n,'quiet':49},*step]]
expected=[R.play(s,i,j) for s,i,j in states];assert [r['quiet'] for r in expected]==[0,1,50] and expected[-1]['win']==3
got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(states)+'.map(([s,i,j])=>M.play(s,i,j))))')
assert got==expected
print('PASS real final placement quiet=0, next quiet=1, synthetic 49 prior quiet then 50 draw')
