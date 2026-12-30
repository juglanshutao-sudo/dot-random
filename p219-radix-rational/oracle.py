import json
from fractions import Fraction
from pathlib import Path
rows=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text());assert len(rows)==504
for z in rows:
 x=abs(Fraction(z['source']));b=z['base'];assert Fraction(int(z['n']),int(z['d']))==x
 whole=int(z['whole'],b);assert whole==x.numerator//x.denominator
 frac=x-whole;seq=z['seq'];k=z['kind'];num=int(seq,b) if seq else 0
 if k=='finite':assert frac==Fraction(num,b**len(seq))
 elif k=='repeating':
  j=z['repeatAt'];p=seq[:j];r=seq[j:];assert r
  assert frac==Fraction(int(p,b) if p else 0,b**len(p))+Fraction(int(r,b),b**len(p)*(b**len(r)-1))
 else:assert len(seq)==64 and Fraction(num,b**64)<=frac<Fraction(num+1,b**64)
 assert int(z['prefix'],b)==(frac*b**32).__floor__()
 # Compare claimed approximate mismatch directly to exact prefix.
 mismatch=next((i+1 for i in range(32) if i>=len(z['approx']) or z['approx'][i]!=z['prefix'][i]),None)
 assert mismatch==z['firstMismatch'] and z['integerMatch']==(z['whole']==z['approxInt'])
print('PASS all',len(rows),'Python Fraction reconstruction and exact 32-digit prefix floor')
