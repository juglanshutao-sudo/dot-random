import pathlib,json,decimal,re
D=decimal.Decimal
z=json.loads((pathlib.Path(__file__).parent/'evidence/states.json').read_text());ps=[('0','10','2'),('-3','7','2'),('0','1','.2'),('1','8','3')]
assert len(z['cases'])==80 and len(z['keys'])==40
for c in z['cases']:
 r=c['actual'];lo,hi,step=map(D,ps[r['i']]);raw=r['raw'];v=D(raw) if re.fullmatch(r'-?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?',raw) else (lo+hi)/2
 allowed=[lo+step*k for k in range(int((hi-lo)/step)+1)];answer=min(allowed,key=lambda x:(abs(v-x),-x))
 assert D(str(r['num']))==answer and not (r['stepMismatch'] or r['under'] or r['over'])
for c in z['keys']:
 r=c['actual'];lo,hi,step=map(D,ps[c['i']]);v=D(str(r['num']));assert v==D(str(round(c['expected'],8))) and lo<=v<=hi and (v-lo)%step==0
print(z['browser'],'80 sanitization cases independent Decimal enumerated legal set, 40 native keyboard states valid PASS')
