import json,pathlib,datetime as dt
j=json.loads((pathlib.Path(__file__).parent/'evidence/native.json').read_text());cfg=[(None,None,2,None,False),('2020-W52','2021-W03',2,None,True),(None,None,3,'2020-W53',False),('2021-W01','2021-W04','any',None,True)]
epoch=dt.date(1970,1,1)
def n(s):
 try:return (dt.date.fromisocalendar(int(s[:4]),int(s[6:]),1)-epoch).days*86400000 if s[4:6]=='-W' else None
 except (TypeError,ValueError):return None
pairs={}
for c in j['cases']:
 a=c['actual'];mi,ma,step,ba,req=cfg[a['i']];v=n(a['s']);lo=n(mi);hi=n(ma);base=lo if lo is not None else n(ba);base=-259200000 if base is None else base;missing=v is None and req;under=v is not None and lo is not None and v<lo;over=v is not None and hi is not None and v>hi;mismatch=v is not None and step!='any' and (v-base)%(604800000*step)!=0
 assert [a['num'],a['valueMissing'],a['rangeUnderflow'],a['rangeOverflow'],a['stepMismatch'],a['badInput'],a['valid']]==[v,missing,under,over,mismatch,False,not(missing or under or over or mismatch)]
 pairs.setdefault((a['i'],a['s']),[]).append(a)
assert all(len(x)==4 and all(z==x[0] for z in x) for x in pairs.values())
for c in j['interactions']:assert c['actual']['num']==n('2021-W02')
print(j['browser'],len(j['cases']),'independent fromisocalendar cases and identical timezone/viewport pairs',len(pairs),'PASS')
