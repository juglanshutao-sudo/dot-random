import json,datetime,re
C=[dict(min=None,max=None,step='2',base=None,required=False),dict(min='2020-W52',max='2021-W03',step='2',base=None,required=True),dict(min=None,max=None,step='3',base='2020-W53',required=False),dict(min='2021-W01',max='2021-W04',step='any',base=None,required=True)]
epoch=datetime.date(1970,1,1)
def ms(s):
 if s is None or not re.fullmatch(r'\d{4}-W\d{2}',s):return None
 y,w=map(int,s.split('-W'))
 try:return (datetime.date.fromisocalendar(y,w,1)-epoch).days*86400000
 except ValueError:return None
def ref(s,c):
 n=ms(s);lo=ms(c['min']);hi=ms(c['max']);base=lo if lo is not None else ms(c['base']);base=base if base is not None else -259200000
 m=n is None and c['required'];u=n is not None and lo is not None and n<lo;o=n is not None and hi is not None and n>hi;step=n is not None and c['step']!='any'and (n-base)%(604800000*int(c['step']))!=0
 return dict(num=n,valueMissing=m,rangeUnderflow=u,rangeOverflow=o,stepMismatch=step,badInput=False,valid=not any([m,u,o,step]))
def check(a,s,i):
 r=ref(s,C[i]);assert all(a[k]==v for k,v in r.items())and ms(a['value'])==r['num'],(a,r,s,i)
if __name__=='__main__':
 a=json.load(open('evidence/native.json'));assert len(a['cases'])==272 and len(a['interactions'])==4
 for r in a['cases']:q=r['actual'];check(q,q['s'],q['i'])
 for r in a['interactions']:check(r['actual'],'2021-W02',1)
 print('PASS 272 archive native ISO-week assignments across four viewport/timezone environments, four typed inputs, independent Python ISO calendar and week step base')
