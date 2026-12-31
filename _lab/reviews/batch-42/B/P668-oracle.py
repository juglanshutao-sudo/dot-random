import re,json
from decimal import Decimal as D
def ms(s):
 if s is None or not re.fullmatch(r'\d{2}:\d{2}(?::\d{2}(?:\.\d{1,3})?)?',s):return None
 v=s.split(':');h,m=map(int,v[:2]);sec=D(v[2])if len(v)>2 else D(0)
 if not 0<=h<24 or not 0<=m<60 or not 0<=sec<60:return None
 return int((D(h*3600+m*60)+sec)*1000)
def ref(s,c):
 x=ms(s);a=ms(c['min']);b=ms(c['max']);base=a if a is not None else ms(c['base']);base=base if base is not None else 0
 if x is None:under=over=step=False
 else:
  if a is not None and b is not None and a>b:under=over=b<x<a
  else:under=a is not None and x<a;over=b is not None and x>b
  step=c['step']!='any' and divmod(x-base,1000*int(c['step']))[1]!=0
 missing=x is None and c['required'];return dict(num=x,rangeUnderflow=under,rangeOverflow=over,stepMismatch=step,valueMissing=missing,badInput=False,valid=not any([under,over,step,missing]))
def check(s,c,r):
 q=ref(s,c);assert all(r[k]==v for k,v in q.items())and ms(r['value'])==q['num'],(s,c,r,q)
if __name__=='__main__':
 rs=json.load(open('evidence/states.json'))['cases'];assert len(rs)==192
 for r in rs:check(r['actual']['s'],r['config'],r['actual'])
 print('PASS 192 archived native time states, independent Decimal civil clock and cyclic allowed range, exact step base/remainder and validity')
