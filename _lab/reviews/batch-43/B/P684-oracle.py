import re,json,math
from decimal import Decimal as D
C=[dict(min=None,max=None,step='1',base=None,required=False),dict(min='0.1',max='1.1',step='0.2',base=None,required=True),dict(min='-2',max='2',step='0.5',base=None,required=False),dict(min=None,max=None,step='0.5',base='0.25',required=False),dict(min='0',max='1',step='any',base=None,required=True)]
def num(s):
 if s is None or not re.fullmatch(r'-?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)(?:[Ee][+-]?[0-9]+)?',s):return None
 v=D(s);return v if math.isfinite(float(v)) else None
def ref(s,c):
 x=num(s);lo=num(c['min']);hi=num(c['max']);b=lo if lo is not None else num(c['base']);b=b if b is not None else D(0)
 u=x is not None and lo is not None and x<lo;o=x is not None and hi is not None and x>hi;m=x is None and c['required'];step=x is not None and c['step']!='any' and (x-b)%D(c['step'])!=0
 return dict(num=float(x)if x is not None else None,valueMissing=m,rangeUnderflow=u,rangeOverflow=o,stepMismatch=step,badInput=False,valid=not any([u,o,m,step]))
def check(r):
 ex=ref(r['s'],C[r['i']]);assert all(r[k]==v for k,v in ex.items()) and num(r['value'])==num(r['s']),(r,ex)
if __name__=='__main__':
 rs=json.load(open('evidence/native.json'));assert len(rs['cases'])==190 and len(rs['typed'])==8
 for x in rs['cases']:check(x['actual'])
 for r in rs['typed']:
  a=r['actual'];assert a['badInput']==(r['keys']!='0.3')
  if r['keys']=='0.3':assert a['num']==.3 and a['valid']
  else:assert a['value']=='' and a['num']is None and not a['valid']
 print('PASS 190 archived native assigned number sanitization and Decimal exact step/limits; 8 actual typed badInput snapshots')
