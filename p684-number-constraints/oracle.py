import json,pathlib,re
from decimal import Decimal as D
j=json.loads((pathlib.Path(__file__).parent/'evidence/native.json').read_text());cfg=[(None,None,'1',None,False),('0.1','1.1','0.2',None,True),('-2','2','0.5',None,False),(None,None,'0.5','0.25',False),('0','1','any',None,True)]
for c in j['cases']:
 a=c['actual'];lo,hi,step,base,req=cfg[a['i']];s=a['s'];n=D(s) if re.fullmatch(r'-?(?:\d+(?:\.\d+)?|\.\d+)(?:[Ee][+-]?\d+)?',s) and s!='1e309' else None
 assert a['num']==(float(n) if n is not None else None)
 under=n is not None and lo is not None and n<D(lo);over=n is not None and hi is not None and n>D(hi);mismatch=n is not None and step!='any' and (n-D(lo or base or '0'))%D(step)!=0
 assert [a['valueMissing'],a['rangeUnderflow'],a['rangeOverflow'],a['stepMismatch'],a['badInput'],a['valid']]==[n is None and req,under,over,mismatch,False,not((n is None and req) or under or over or mismatch)]
for c in j['typed']:assert c['actual']['badInput']==(c['keys']!='0.3')
print(j['browser'],len(j['cases']),'independent Decimal validity cases and',len(j['typed']),'typed states PASS')
