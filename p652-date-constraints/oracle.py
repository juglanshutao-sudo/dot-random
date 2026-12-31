import pathlib,json,datetime,collections
z=json.loads((pathlib.Path(__file__).parent/'evidence/states.json').read_text());assert len(z['cases'])==180
epoch=datetime.date(1970,1,1).toordinal()
def day(s):
 try:y,m,d=map(int,s.split('-'));return datetime.date(y,m,d).toordinal()-epoch
 except:return None
groups={};flags=collections.Counter()
for c in z['cases']:
 r=c['actual'];a=c['config'];v=day(r['s']);lo=day(a['min']);hi=day(a['max']);base=lo if lo is not None else day(a['base']) if a['base'] is not None else 0;missing=v is None and a['required'];under=v is not None and lo is not None and v<lo;over=v is not None and hi is not None and v>hi;step=v is not None and a['step']!='any' and (v-base)%int(a['step'])!=0;ex={'valueMissing':missing,'rangeUnderflow':under,'rangeOverflow':over,'stepMismatch':step,'badInput':False,'valid':not(missing or under or over or step),'num':None if v is None else v*86400000}
 assert all(r[k]==x for k,x in ex.items()) and r['value']==('' if v is None else r['s'])
 for k in ['valueMissing','rangeUnderflow','rangeOverflow','stepMismatch','valid']:flags[k]+=r[k]
 groups.setdefault((r['i'],r['s']),[]).append(r)
assert len(groups)==90 and all(len(v)==2 and v[0]==v[1] for v in groups.values())
print(z['browser'],'180 actual dates, 90 paired timezone cases identical, flags',dict(flags),'PASS')
