import re,json
def leap(y):return y%4==0 and(y%100!=0 or y%400==0)
def days(s):
 if s is None or not re.fullmatch(r'\d{4}-\d{2}-\d{2}',s):return None
 y,m,d=map(int,s.split('-'));month=[31,28+leap(y),31,30,31,30,31,31,30,31,30,31]
 if not 1<=m<=12 or not 1<=d<=month[m-1]:return None
 c=y-1;ordinal=365*c+c//4-c//100+c//400+sum(month[:m-1])+d;return ordinal-719163
def ref(s,c):
 n=days(s);lo=days(c['min']);hi=days(c['max']);base=lo if lo is not None else days(c['base']);base=base if base is not None else 0
 flags=dict(valueMissing=n is None and c['required'],rangeUnderflow=n is not None and lo is not None and n<lo,rangeOverflow=n is not None and hi is not None and n>hi,stepMismatch=n is not None and c['step']!='any' and (n-base)%int(c['step'])!=0,badInput=False)
 return dict(value=s if n is not None else '',num=n*86400000 if n is not None else None,date=s+'T00:00:00.000Z' if n is not None else None,valid=not any(flags.values()),**flags)
def check(s,c,r):
 ex=ref(s,c);assert all(r[k]==v for k,v in ex.items()),(s,c,r,ex)
if __name__=='__main__':
 a=json.load(open('evidence/states.json'));assert len(a['cases'])==180
 for r in a['cases']:check(r['actual']['s'],r['config'],r['actual'])
 print('PASS 180 native date states archived two timezones, independent Gregorian ordinal leap/day count, UTC epoch and range/step/required flags')
