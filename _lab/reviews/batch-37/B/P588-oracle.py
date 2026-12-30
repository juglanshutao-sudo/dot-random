import json,re,decimal
from decimal import Decimal as D
P=[(D(0),D(10),D(2)),(D(-3),D(7),D(2)),(D(0),D(1),D('.2')),(D(1),D(8),D(3))]
def predict(raw,i):
 lo,hi,step=P[i];allowed=[lo+k*step for k in range(int((hi-lo)//step)+1)]
 v=D(raw)if re.fullmatch(r'-?(?:\d+(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d+)?',raw)else (lo+hi)/2
 v=max(lo,min(hi,v));return float(min(allowed,key=lambda x:(abs(x-v),-x)))
if __name__=='__main__':
 z=json.load(open('evidence/states.json'))
 for q in z['cases']:
  a=q['actual'];v=predict(a['raw'],a['i']);assert abs(v-a['num'])<1e-8 and abs(v-a['ref'])<1e-8 and not a['stepMismatch'] and not a['under'] and not a['over']
 for q in z['keys']:
  a=q['actual'];lo,hi,s=P[q['i']];assert D(str(a['num'])) in [lo+i*s for i in range(int((hi-lo)//s)+1)]
  assert abs(a['num']-q['expected'])<1e-8 and not a['stepMismatch']
 print('PASS',len(z['cases']),'archived actual sanitizers via Decimal nearest lattice / tie up;',len(z['keys']),'native keyboard states')
